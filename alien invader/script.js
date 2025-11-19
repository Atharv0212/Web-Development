const master1 = document.getElementById('master1')
const master2 = document.getElementById('master2')
const ship = document.getElementById('ship')
document.addEventListener("keyfunction",func);

master1.style.top = '20px'
master2.style.top = '140px'
ship.style.top = '500px'
ship.style.left = '580.px'

let shipleftpos = 580
let master1pos = 20
let master2pos = 140

function func(event){
    event.key === "Arrowleft" 
    "Arrowright"
}
function shiftpos(event){
   switch (event.key) {
    case "Arrowleft" :
        shipleftpos -= 20
        ship.style.left = shipleftpos + 'px';
        console.log(shipleftpos)
        break;
    case "ArrowRight" :
        shipleftpos += 20
        ship.style.left = shipleftpos + 'px';
        break;
}
}

function poschange(){
    master1pos += 10
    master2pos += 10
    master1.style.top = master1pos + 'px'
    master2.style.top = master2pos + 'px'
    //setTimeout(poschange, 1000)
}

poschange()
