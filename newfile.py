
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

catalog = {
"اکشن": [
"Marvel's Spider-Man 2","God of War Ragnarök",
"Black Myth: Wukong","Stellar Blade","Returnal",
"Demon's Souls","The Last of Us Part I",
"The Last of Us Part II Remastered","Sifu",
"Devil May Cry 5","Final Fantasy XVI","Lies of P",
"Control","Uncharted Legacy of Thieves",
"Wo Long Fallen Dynasty","Nioh 2",
"Ghost of Tsushima","Horizon Forbidden West",
"Ratchet & Clank Rift Apart","Rise of the Ronin"
],
"ماجراجویی": [
"Astro Bot","It Takes Two","Split Fiction",
"Hogwarts Legacy","Kena Bridge of Spirits","Stray",
"Death Stranding","Life is Strange True Colors",
"The Pathless","Jusant","Prince of Persia The Lost Crown",
"Sackboy A Big Adventure","Psychonauts 2",
"Sonic Frontiers","Tomb Raider Remastered",
"Indiana Jones Great Circle","Outer Wilds",
"Journey to the Savage Planet","A Plague Tale Requiem",
"Avatar Frontiers of Pandora"
],
"ورزشی": [
"EA Sports FC 26","NBA 2K26","WWE 2K26",
"MLB The Show 26","Madden NFL 26","NHL 26",
"F1 25","TopSpin 2K25","PGA Tour 2K25",
"Cricket 24","Rugby 25","Session Skate Sim",
"Tony Hawk Pro Skater 3+4","Riders Republic",
"UFC 5","eFootball","College Football 26",
"Everybody's Golf","Roller Champions","AO Tennis 2"
],
"ماشین": [
"Gran Turismo 7","Forza Horizon 5",
"Need for Speed Unbound","The Crew Motorfest",
"DiRT 5","WRC Generations","WRC 10",
"EA Sports WRC","MotoGP 25","RIDE 5",
"Hot Wheels Unleashed 2","Trackmania","Wreckfest",
"Dakar Desert Rally","Assetto Corsa Competizione",
"LEGO 2K Drive","Sonic Racing CrossWorlds",
"Crash Team Racing","F1 25","Need for Speed Heat"
]
}

games = []
for genre, names in catalog.items():
    for name in names:
        games.append({
            "name": name,
            "genre": genre
        })

data = json.dumps(games, ensure_ascii=False)

HTML = r'''
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARTIN GAME</title>
<style>
*{box-sizing:border-box}
body{
margin:0;background:#090914;color:white;
font-family:Tahoma,Arial,sans-serif
}
header{
padding:28px 12px;text-align:center;
background:linear-gradient(120deg,#17132e,#32145a);
border-bottom:2px solid #9b4dff
}
.logo{font-size:35px;font-weight:bold;color:#d9b8ff}
header p{color:#c7b7dc}
.container{max-width:1150px;margin:auto;padding:17px}
.hero{
background:linear-gradient(120deg,#251342,#101b38);
border-radius:20px;padding:22px;margin-bottom:20px
}
.hero p{line-height:2;color:#d2c4e7}
.search{
width:100%;padding:16px;border-radius:12px;
border:1px solid #6840a0;background:#17172a;
color:white;font-size:16px;margin:12px 0 18px
}
.categories{display:flex;gap:8px;flex-wrap:wrap}
button{
border:0;border-radius:10px;padding:12px 15px;
background:#28213d;color:white;cursor:pointer
}
button.active,button:hover{background:#9148e8}
.grid{
display:grid;
grid-template-columns:repeat(auto-fill,minmax(155px,1fr));
gap:14px
}
.card{
background:#171727;border:1px solid #302544;
border-radius:15px;overflow:hidden
}
.card img{
width:100%;height:160px;object-fit:cover;
background:#252039
}
.content{padding:12px}
.card h3{font-size:14px;min-height:38px;line-height:1.8}
.genre{color:#c99aff;font-size:12px}
.actions{display:flex;gap:7px;margin-top:12px}
.actions button{flex:1}
.modal{
display:none;position:fixed;inset:0;
background:#000d;align-items:center;
justify-content:center;padding:15px;z-index:5
}
.modalbox{
background:#19172a;border:1px solid #9b4dff;
border-radius:18px;padding:18px;
max-width:450px;width:100%
}
.modalbox img{width:100%;border-radius:12px}
#count{color:#c99aff}
footer{text-align:center;padding:30px;color:#8f83a5}
</style>
</head>
<body>
<header>
<div class="logo">🎮 ARTIN GAME</div>
<p>دنیای بهترین بازی های پلی استیشن ۵</p>
</header>

<div class="container">
<div class="hero">
<h2>به دنیای بازی ها خوش اومدی!</h2>
<p>۸۰ بازی جذاب در چهار سبک مختلف؛ بازی مورد علاقه ات رو پیدا کن!</p>
</div>

<input id="search" class="search" placeholder="🔍 جستجوی بازی...">

<div class="categories" id="categories">
<button class="active" data-cat="همه">همه</button>
<button data-cat="اکشن">⚔️ اکشن</button>
<button data-cat="ماجراجویی">🌍 ماجراجویی</button>
<button data-cat="ورزشی">⚽ ورزشی</button>
<button data-cat="ماشین">🏎 ماشین</button>
<button data-cat="علاقه">⭐ علاقه مندی</button>
</div>

<h3>🔥 بازی ها <span id="count"></span></h3>
<p id="status">در حال دریافت عکس بازی ها...</p>
<div class="grid" id="games"></div>
</div>

<div class="modal" id="modal">
<div class="modalbox">
<button id="close">بستن ✖</button>
<div id="details"></div>
</div>
</div>

<footer>ARTIN GAME ❤️</footer>

<script>
const games = __DATA__;
const fallback =
"https://placehold.co/600x400/171d30/d5b6ff?text=ARTIN+GAME";

let category="همه";
let favorites=[];

function render(){
let q=document.getElementById("search").value.toLowerCase();
let list=games.filter(g=>{
let ok=category==="همه" ||
(category==="علاقه" && favorites.includes(g.name)) ||
g.genre===category;
return ok && g.name.toLowerCase().includes(q);
});

document.getElementById("count").textContent=
"("+list.length+" بازی)";

let area=document.getElementById("games");
area.innerHTML="";

list.forEach(g=>{
let card=document.createElement("div");
card.className="card";

let img=document.createElement("img");
img.src=g.image || fallback;
img.loading="lazy";
img.alt=g.name;
img.onerror=()=>img.src=fallback;

let content=document.createElement("div");
content.className="content";

let title=document.createElement("h3");
title.textContent=g.name;

let genre=document.createElement("div");
genre.className="genre";
genre.textContent=g.genre;

let actions=document.createElement("div");
actions.className="actions";

let info=document.createElement("button");
info.textContent="جزئیات";
info.onclick=()=>showDetails(g);

let fav=document.createElement("button");
fav.textContent=favorites.includes(g.name)?"⭐":"☆";
fav.onclick=()=>{
if(favorites.includes(g.name)){
favorites=favorites.filter(x=>x!==g.name);
}else favorites.push(g.name);
render();
};

actions.append(info,fav);
content.append(title,genre,actions);
card.append(img,content);
area.append(card);
});

if(!list.length) area.textContent="بازی پیدا نشد!";
}

document.getElementById("categories").onclick=e=>{
let b=e.target.closest("button");
if(!b)return;
category=b.dataset.cat;
document.querySelectorAll(".categories button")
.forEach(x=>x.classList.remove("active"));
b.classList.add("active");
render();
};

document.getElementById("search").oninput=render;

function showDetails(g){
let area=document.getElementById("details");
area.innerHTML="";
let img=document.createElement("img");
img.src=g.image||fallback;
img.onerror=()=>img.src=fallback;
let title=document.createElement("h2");
title.textContent=g.name;
let genre=document.createElement("p");
genre.textContent="سبک: "+g.genre;
let platform=document.createElement("p");
platform.textContent="پلتفرم: PS5";
area.append(img,title,genre,platform);
document.getElementById("modal").style.display="flex";
}

document.getElementById("close").onclick=()=>{
document.getElementById("modal").style.display="none";
};

document.getElementById("modal").onclick=e=>{
if(e.target.id==="modal")
e.currentTarget.style.display="none";
};

async function findImage(g){
try{
const api="https://en.wikipedia.org/w/api.php"+
"?action=query&format=json&formatversion=2"+
"&generator=search&gsrnamespace=0"+
"&gsrsearch="+encodeURIComponent(g.name+" video game")+
"&gsrlimit=5&prop=pageimages"+
"&piprop=thumbnail&pithumbsize=600&pilimit=5&origin=*";

const response=await fetch(api);
if(!response.ok) return;
const result=await response.json();
const pages=result.query?.pages || [];

let page=pages.find(p=>
p.thumbnail &&
p.title.toLowerCase().includes(g.name.toLowerCase())
);

if(!page){
page=pages.find(p=>p.thumbnail);
}

if(page?.thumbnail?.source){
g.image=page.thumbnail.source;
}
}catch(e){
console.log("Image error:",g.name);
}
}

async function loadImages(){
for(let i=0;i<games.length;i+=4){
await Promise.all(games.slice(i,i+4).map(findImage));
render();
document.getElementById("status").textContent=
"دریافت عکس ها: "+Math.min(i+4,80)+" از ۸۰";
}
document.getElementById("status").textContent=
"دریافت عکس ها تمام شد.";
}

render();
loadImages();
</script>
</body>
</html>
'''

PAGE = HTML.replace("__DATA__", data)

class Site(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type","text/html; charset=utf-8")
        self.send_header("Cache-Control","no-store")
        self.end_headers()
        self.wfile.write(PAGE.encode("utf-8"))

print("ARTIN GAME is running!")
print("http://127.0.0.1:8080")

server=HTTPServer(("0.0.0.0",8080),Site)
server.serve_forever()
