// Get chat container
const chat = document.getElementById("chat");

// Current Time
function getTime() {

    const now = new Date();

    return now.toLocaleTimeString([], {
        hour: '2-digit',
        minute: '2-digit'
    });

}

// Add User Message
function addUserMessage(message){

    chat.innerHTML += `

    <div class="user">

        <div class="message">

            ${message}

            <span class="time">${getTime()}</span>

        </div>

    </div>

    `;

}

// Add Bot Message
function addBotMessage(message){

    chat.innerHTML += `

    <div class="bot">

        <div class="avatar">

            🤖

        </div>

        <div class="message">

            ${message}

            <span class="time">${getTime()}</span>

        </div>

    </div>

    `;

}

// Typing Animation
function showTyping(){

    chat.innerHTML += `

    <div class="bot" id="typing">

        <div class="avatar">

            🤖

        </div>

        <div class="message">

            <div class="typing">

                <span></span>

                <span></span>

                <span></span>

            </div>

        </div>

    </div>

    `;

    scrollBottom();

}

// Remove Typing Animation
function removeTyping(){

    let typing=document.getElementById("typing");

    if(typing){

        typing.remove();

    }

}

// Scroll Automatically
function scrollBottom(){

    chat.scrollTop=chat.scrollHeight;

}

// Send Message
function sendMessage(){

    let input=document.getElementById("message");

    let message=input.value.trim();

    if(message===""){

        return;

    }

    addUserMessage(message);

    scrollBottom();

    input.value="";

    showTyping();

    fetch("/chat",{

        method:"POST",

        headers:{

            "Content-Type":"application/json"

        },

        body:JSON.stringify({

            message:message

        })

    })

    .then(response=>response.json())

    .then(data=>{

        removeTyping();

        addBotMessage(data.reply);

        scrollBottom();

    })

    .catch(error=>{

        removeTyping();

        addBotMessage("Sorry, something went wrong.");

    });

}

// Press Enter
document.getElementById("message")

.addEventListener("keypress",function(event){

    if(event.key==="Enter"){

        sendMessage();

    }

});

// Clear Chat
function clearChat(){

    chat.innerHTML=`

    <div class="bot">

        <div class="avatar">

            🤖

        </div>

        <div class="message">

            Hello 👋<br><br>

            I am your CodeAlpha AI Assistant.<br>

            Ask me anything about internships, certificates or projects.

            <span class="time">

                Just Now

            </span>

        </div>

    </div>

    `;

}