function sendMessage(){

let input=document.getElementById("userInput");
let message=input.value.trim();

if(message==="") return;

let chatbox=document.getElementById("chatbox");

chatbox.innerHTML += "<div class='user-message'>"+message+"</div>";

fetch("/get",{
method:"POST",
headers:{
"Content-Type":"application/x-www-form-urlencoded"
},
body:"msg="+message
})
.then(response=>response.text())
.then(data=>{
chatbox.innerHTML += "<div class='bot-message'>"+data+"</div>";
chatbox.scrollTop = chatbox.scrollHeight;
});

input.value="";
}