    let tit=document.getElementById("tit")
    tit.addEventListener("click",()=>{
      if (tit.value=="Logout"){
        window.location.href="/logout/"
      }
    })