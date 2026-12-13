// Optional instructor-only checks; Node is not a workshop runtime dependency.
const {test}=require('node:test');
const assert=require('node:assert/strict');
const vm=require('node:vm');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const window={markdownit:require('../assets/vendor/markdown-it/markdown-it.min.js'),texmath:require('../assets/vendor/markdown-it-texmath/texmath.js'),katex:require('../assets/vendor/katex/katex.min.js')};
vm.runInNewContext(fs.readFileSync(path.join(root,'lab_9/static/format.js'),'utf8'),{window});
test('bold and maths render locally',()=>{
 const html=window.renderAssistantMarkdown('**Bonjour** $x^2$');
 assert.match(html,/<strong>Bonjour<\/strong>/);assert.match(html,/class="katex"/);
});
test('assistant HTML and image markup cannot inject HTML',()=>{
 const html=window.renderAssistantMarkdown('<script>alert(1)</script> ![x](bad.png)');
 assert.doesNotMatch(html,/<script>|<img/);
});
test('completed image exercise links to the actual output URL',()=>{
 const context={window:{},document:{createElement(tag){return{tag,children:[],append(child){this.children.push(child);}}}}};
 vm.runInNewContext(fs.readFileSync(path.join(root,'lab_9/solution/exercise.js'),'utf8'),context);
 const container={children:[],append(child){this.children.push(child);}};
 context.window.showGeneratedImage(container,'/outputs/abc.png','A robot');
 const link=container.children[0];assert.equal(link.href,'/outputs/abc.png');
 assert.equal(link.children[0].src,link.href);assert.equal(link.children[0].alt,'A robot');
});

// Exercise the real frontend handlers with a small DOM fixture, without a browser dependency.
function frontend(stage, events=[]) {
 const ids=new Map();
 class Element {
  constructor(tag) {this.tag=tag;this.children=[];this.listeners={};this.attributes={};this.files=[];this.value='';this.checked=false;this.disabled=false;this.className='';this.textContent='';this.innerHTML='';
   this.classList={add:name=>{this.className+=' '+name;},toggle:(name,on)=>{if(on)this.className+=' '+name;}};
  }
  append(...children){for(const child of children){child.parent=this;this.children.push(child);}}
  insertBefore(child,before){child.parent=this;this.children.splice(this.children.indexOf(before),0,child);}
  remove(){if(this.parent)this.parent.children=this.parent.children.filter(x=>x!==this);if(this.id)ids.delete(this.id);}
  replaceChildren(){for(const child of [...this.children])child.remove();this.children=[];}
  setAttribute(name,value){this.attributes[name]=value;}
  removeAttribute(name){delete this.attributes[name];}
  addEventListener(name,callback){this.listeners[name]=callback;}
  scrollIntoView(){}
  focus(){}
  get lastElementChild(){return this.children.at(-1);}
 }
 const html=fs.readFileSync(path.join(root,`lab_${stage}/static/index.html`),'utf8');
 for(const match of html.matchAll(/<([a-z]+)[^>]*\bid="([^"]+)"[^>]*>/g)){
  const element=new Element(match[1]);element.id=match[2];ids.set(element.id,element);
 }
 ids.get('conversation').append(ids.get('empty'));
 ids.get('system-prompt').value='Be brief';
 if(ids.has('thinking-depth'))ids.get('thinking-depth').value='512';
 if(ids.has('image-resolution'))ids.get('image-resolution').value='256';
 const calls=[];
 const context={document:{getElementById:id=>ids.get(id)||null,createElement:tag=>new Element(tag)},window:{renderAssistantMarkdown:text=>text},TextDecoder,
  fetch:async(url,options)=>{
   calls.push({url,body:options?.body&&JSON.parse(options.body)});
   let delivered=false;
   return{ok:true,json:async()=>({stage,messages:[]}),body:{getReader:()=>({read:async()=>{
    if(delivered)return{done:true};delivered=true;
    return{done:false,value:new TextEncoder().encode(events.map(e=>JSON.stringify(e)+'\n').join(''))};
   }})}};
  }};
 vm.createContext(context);
 vm.runInContext(fs.readFileSync(path.join(root,`lab_${stage}/solution/exercise.js`),'utf8'),context);
 vm.runInContext(fs.readFileSync(path.join(root,`lab_${stage}/static/app.js`),'utf8'),context);
 return{ids,context,calls};
}
for(const stage of [3,4,5,9])test(`lab ${stage}: progressive controls, streaming and reset`,async()=>{
 const events=[{type:'request',server:'Qwen',payload:{messages:[]}},{type:'token',text:'Bonjour'}];
 if(stage>=5)events.push({type:'thinking',text:'Checking'});
 if(stage===9)events.push({type:'tool_start',prompt:'robot'},{type:'progress',stage:'sampling',completed:2,total:4},
  {type:'image',url:'/outputs/robot.png',prompt:'robot'},{type:'token',text:'Image créée'});
 events.push({type:'done'});
 const {ids,calls}=frontend(stage,events);
 await new Promise(setImmediate);
 assert.equal(ids.get('send').disabled,false);
 assert.equal(ids.has('memory'),stage>=4);
 assert.equal(ids.has('thinking'),stage>=5);
 assert.equal(ids.has('image-generation'),stage===9);
 assert.equal(ids.has('image'),stage===9);
 if(stage>=5){assert.equal(ids.get('thinking-depth').disabled,true);ids.get('thinking').checked=true;ids.get('thinking').listeners.change();assert.equal(ids.get('thinking-depth').disabled,false);}
 if(stage===9){assert.equal(ids.get('image-resolution').disabled,true);ids.get('image-generation').checked=true;ids.get('image-generation').listeners.change();assert.equal(ids.get('image-resolution').disabled,false);}
 ids.get('message').value='Bonjour';
 await ids.get('composer').listeners.submit({preventDefault(){}});
 const conversation=ids.get('conversation');
 assert.equal(conversation.children.length,2);
 assert.equal(conversation.children[0].className,'bubble user');
 assert.equal(conversation.children[1].className,'bubble assistant');
 assert.equal(conversation.children[1].children[0].textContent,'Qwen');
 assert.equal(ids.get('status').textContent,'Terminé.');
 assert.equal(ids.get('send').disabled,false);
 const request=calls.find(c=>c.url==='/api/chat').body;
 assert.equal(request.thinking_enabled,stage>=5);
 assert.equal(request.image_generation_enabled,stage===9);
 assert.equal(request.resolution,256);assert.equal(request.preview,false);
 if(stage===9){const link=conversation.children[1].children.find(c=>c.tag==='a');assert.equal(link.href,'/outputs/robot.png');assert.match(link.children[0].className,/generated-image/);}
 await ids.get('new-chat').onclick();
 assert.equal(conversation.children.length,1);assert.equal(conversation.children[0].id,'empty');
});
