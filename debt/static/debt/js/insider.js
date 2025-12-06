        let addpay=document.getElementById("addpay")
        let cancel=document.getElementById("cancel")
        let accept=document.getElementById("accept")
        let partial=document.getElementById("partial")
        let full=document.getElementById("full")

        let box=document.querySelector(".box")
        let amoentry=document.getElementById("amoentry")
        addpay.addEventListener("click",()=>{
            box.style.visibility="visible"            
        })
        cancel.addEventListener("click",()=>{
            box.style.visibility="hidden" 
            amoentry.style.visibility="hidden"
        })
        partial.addEventListener("click",()=>{
            amoentry.style.visibility="visible"
        })
        full.addEventListener("click",()=>{
            full.value="on"
        })

        accept.addEventListener("click", function() {
            let username=document.getElementById("username").innerText
            let rem = document.getElementById("rem").innerText;
            let reminder = document.getElementById("rem");
            let paytm=document.getElementById("payed")
            let payed = document.getElementById("payed").innerText;
            let entry=amoentry.value
            let id=document.getElementById("id").innerText
            fetch("/submit-payment/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": "{{ csrf_token }}" 
                },
                body: JSON.stringify({
                    id:id,
                    username:username,
                    remaining: rem,
                    payed: payed,
                    entry:entry,
                    full:full.value
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.status=="ok" && data.total_amount==0 || data.status=="ok" && full.value=="on"){
                    window.location.href="/welcome/"
                }
                reminder.innerHTML=JSON.stringify(data.total_amount)
                paytm.innerHTML=JSON.stringify(data.payment)
                
            });
            box.style.visibility="hidden" 
            amoentry.style.visibility="hidden"
        });