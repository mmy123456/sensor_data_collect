document.addEventListener('DOMContentLoaded',()=>{
  document.querySelectorAll('.nav-link[href="/admin/"]').forEach(el=>{
    let li=el.closest('.nav-item')||el.parentElement
    if(li) li.style.display='none'
  })
  document.querySelectorAll('.main-footer .float-right,.main-footer b').forEach(el=>el.style.display='none')
})
