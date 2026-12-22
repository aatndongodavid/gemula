// Assemble le PSD : groupes, calques nommés, masques de fusion, modes et opacités.
const {writePsdBuffer}=require('ag-psd'),fs=require('fs');
const d=process.argv[2],m=JSON.parse(fs.readFileSync(d+'/manifest.json'));
const data=(f,w,h)=>({width:w,height:h,data:new Uint8ClampedArray(fs.readFileSync(d+'/'+f))});
const groups=[];
for(const l of m.layers){
 let g=groups.find(x=>x.name===l.group); if(!g)groups.push(g={name:l.group,opened:true,children:[]});
 const c={name:l.name,left:l.left,top:l.top,blendMode:l.mode,opacity:l.opacity,imageData:data(l.file,l.w,l.h)};
 if(l.mask){const k=l.mask,a=fs.readFileSync(d+'/'+k.file),px=new Uint8ClampedArray(a.length*4);
  for(let i=0;i<a.length;i++){px[i*4]=px[i*4+1]=px[i*4+2]=a[i];px[i*4+3]=255}
  c.mask={left:k.left,top:k.top,right:k.left+k.w,bottom:k.top+k.h,defaultColor:0,imageData:{width:k.w,height:k.h,data:px}}}
 g.children.push(c)}
fs.writeFileSync(process.argv[3],writePsdBuffer({width:m.width,height:m.height,children:groups,
 imageData:data('composite.rgba',m.width,m.height),
 imageResources:{resolutionInfo:{horizontalResolution:100,horizontalResolutionUnit:'PPI',widthUnit:'Centimeters',verticalResolution:100,verticalResolutionUnit:'PPI',heightUnit:'Centimeters'}}},{compress:true}));
