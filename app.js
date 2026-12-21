const CATEGORIES = ["Study", "Work", "Personal", "Health"];
const STORAGE_KEY = "taskflow_cli_tasks_v1";
let tasks = JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]");
let nextId = tasks.reduce((m,t)=>Math.max(m,t.id||0),0)+1;
const $ = id => document.getElementById(id);
const escapeHTML = value => String(value).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const save = () => localStorage.setItem(STORAGE_KEY, JSON.stringify(tasks));
function notify(message){const el=$("toast");el.textContent=message;el.classList.add("show");clearTimeout(notify.timer);notify.timer=setTimeout(()=>el.classList.remove("show"),2300);}
function categoryTag(category){return `<span class="category-pill">${escapeHTML(category)}</span>`;}
function statusTag(status){return `<span class="status-pill ${status.toLowerCase()}">${status}</span>`;}
function empty(message,sub=""){return `<div class="empty-state"><strong>${message}</strong>${sub}</div>`;}
function stats(){
 const total=tasks.length, completed=tasks.filter(t=>t.status==="Completed").length, pending=total-completed, rate=total?Math.round(completed/total*100):0;
 $("totalCount").textContent=total;$("pendingCount").textContent=pending;$("completedCount").textContent=completed;$("completionRate").textContent=rate+"%";$("completionBar").style.width=rate+"%";
 $("categoryBreakdown").innerHTML=CATEGORIES.map(c=>{const n=tasks.filter(t=>t.category===c).length;return `<div><div class="category-line-top"><span>${c}</span><span>${n} task${n===1?"":"s"}</span></div><div class="category-track"><span style="width:${total?n/total*100:0}%"></span></div></div>`}).join("");
}
function taskRow(t,full=false){
 return `<div class="task-row"><div class="task-main"><strong>${escapeHTML(t.title)}</strong><small>${escapeHTML(t.description||"No description")}</small></div>${categoryTag(t.category)}${statusTag(t.status)}<div class="row-actions"><button class="icon-btn" title="${t.status==="Pending"?"Mark completed":"Mark pending"}" data-action="toggle" data-id="${t.id}">${t.status==="Pending"?"✓":"↶"}</button><button class="icon-btn" title="Delete task" data-action="delete" data-id="${t.id}">×</button></div></div>`;
}
function render(){
 stats();
 const recent=[...tasks].slice(-4).reverse();
 $("recentTasks").innerHTML=recent.length?recent.map(t=>taskRow(t)).join(""):empty("No tasks yet","Add your first task to get started.");
 const query=$("searchInput").value.toLowerCase(),cat=$("categoryFilter").value,status=$("statusFilter").value;
 const filtered=tasks.filter(t=>t.title.toLowerCase().includes(query)&&(cat==="All"||t.category===cat)&&(status==="All"||t.status===status)).slice().reverse();
 $("allTasks").innerHTML=filtered.length?filtered.map(t=>taskRow(t,true)).join(""):empty("No matching tasks","Try changing your search or filters.");
 $("taskListCount").textContent=`${filtered.length} task${filtered.length===1?"":"s"}`;
}
function openModal(){$("taskModal").classList.add("open");$("taskModal").setAttribute("aria-hidden","false");$("taskTitle").focus();}
function closeModal(){$("taskModal").classList.remove("open");$("taskModal").setAttribute("aria-hidden","true");$("taskForm").reset();}
function navigate(view){
 document.querySelectorAll(".page").forEach(p=>p.classList.remove("active"));
 $(view+"View").classList.add("active");
 document.querySelectorAll(".nav-link").forEach(b=>b.classList.toggle("active",b.dataset.view===view));
 $("breadcrumbCurrent").textContent=({dashboard:"Dashboard",tasks:"My Tasks",analyzer:"Progress Analyzer"})[view];
 $("sidebar").classList.remove("open");
 if(view==="dashboard"||view==="tasks")render();
}
document.querySelectorAll(".nav-link").forEach(b=>b.addEventListener("click",()=>navigate(b.dataset.view)));
document.querySelectorAll("[data-go]").forEach(b=>b.addEventListener("click",()=>navigate(b.dataset.go)));
$("mobileMenu").addEventListener("click",()=>$("sidebar").classList.toggle("open"));
$("quickAdd").addEventListener("click",openModal);$("addTaskBtn").addEventListener("click",openModal);
$("closeModal").addEventListener("click",closeModal);$("cancelModal").addEventListener("click",closeModal);
$("taskModal").addEventListener("click",e=>{if(e.target===$("taskModal"))closeModal();});
$("taskForm").addEventListener("submit",e=>{
 e.preventDefault();const title=$("taskTitle").value.trim(),description=$("taskDescription").value.trim();
 if(!title||!description)return;
 tasks.push({id:nextId++,title:title[0].toUpperCase()+title.slice(1),description,category:$("taskCategory").value,status:"Pending"});
 save();render();closeModal();notify("Task added successfully.");
});
function handleTaskAction(e){
 const b=e.target.closest("[data-action]");if(!b)return;const id=Number(b.dataset.id),task=tasks.find(t=>t.id===id);if(!task)return;
 if(b.dataset.action==="toggle"){task.status=task.status==="Pending"?"Completed":"Pending";notify("Task status updated.");}
 if(b.dataset.action==="delete"){tasks=tasks.filter(t=>t.id!==id);notify("Task deleted.");}
 save();render();
}
$("recentTasks").addEventListener("click",handleTaskAction);$("allTasks").addEventListener("click",handleTaskAction);
["searchInput","categoryFilter","statusFilter"].forEach(id=>$(id).addEventListener("input",render));

function analyzerRow(title="",category="Study",status="Pending"){
 const row=document.createElement("div");row.className="analyzer-row";
 row.innerHTML=`<input class="analysis-title" maxlength="80" placeholder="Task title" value="${escapeHTML(title)}" required><select class="analysis-category">${CATEGORIES.map(c=>`<option ${c===category?"selected":""}>${c}</option>`).join("")}</select><select class="analysis-status"><option ${status==="Pending"?"selected":""}>Pending</option><option ${status==="Completed"?"selected":""}>Completed</option></select><button type="button" class="remove-row" aria-label="Remove task">×</button>`;
 row.querySelector(".remove-row").addEventListener("click",()=>{if($("analyzerRows").children.length>1)row.remove();else notify("Keep at least one task row.");});
 $("analyzerRows").appendChild(row);
}
function getAnalysisTasks(){return [...$("analyzerRows").querySelectorAll(".analyzer-row")].map(r=>({title:r.querySelector(".analysis-title").value.trim(),category:r.querySelector(".analysis-category").value,status:r.querySelector(".analysis-status").value}));}
$("addAnalyzerRow").addEventListener("click",()=>analyzerRow());
$("analyzerForm").addEventListener("submit",e=>{
 e.preventDefault();const data=getAnalysisTasks();if(data.some(t=>!t.title)){notify("Please enter a title for each task.");return;}
 const total=data.length,done=data.filter(t=>t.status==="Completed"),pending=data.filter(t=>t.status==="Pending"),rate=total?done.length/total*100:0;
 const counts=CATEGORIES.map(c=>[c,data.filter(t=>t.category===c).length]);
 $("reportContent").classList.remove("empty-report");
 $("reportContent").innerHTML=`<div class="report-metrics"><div class="report-metric"><span>Total tasks</span><strong>${total}</strong></div><div class="report-metric"><span>Completed</span><strong>${done.length}</strong></div><div class="report-metric"><span>Pending</span><strong>${pending.length}</strong></div></div><div class="category-line-top"><span>Overall completion</span><strong>${rate.toFixed(2)}%</strong></div><div class="report-progress"><span style="width:${rate}%"></span></div><div class="report-section-title">Tasks by category</div>${counts.map(([c,n])=>`<div class="report-category"><span>${c}</span><strong>${n}</strong></div>`).join("")}<div class="report-section-title">Pending tasks</div>${pending.length?`<ol class="report-title-list">${pending.map(t=>`<li>${escapeHTML(t.title)}</li>`).join("")}</ol>`:"<p class='report-category'>None</p>"}<div class="report-section-title">Completed tasks</div>${done.length?`<ol class="report-title-list">${done.map(t=>`<li>${escapeHTML(t.title)}</li>`).join("")}</ol>`:"<p class='report-category'>None</p>"}`;
});
analyzerRow();render();
