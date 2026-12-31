(()=>{"use strict";
const bee64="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";
const brand="Did I Ever Tell You About …?", tag="One question. One memory. One story.", guidance="Start with the main question, then use any follow-ups that help you tell the story.", motto="You're capturing memories, not writing a finished book.", credit="Deborah Kerr  |  memories.dskerr.com  |  debbie@dskerr.com";
const loaded={};
function load(url,global){if(window[global])return Promise.resolve(window[global]);if(!loaded[url])loaded[url]=new Promise((resolve,reject)=>{const s=document.createElement("script");s.src=url;s.onload=()=>window[global]?resolve(window[global]):reject(new Error("Library unavailable"));s.onerror=()=>{delete loaded[url];reject(new Error("Could not load document tools"))};document.head.append(s)});return loaded[url]}
const bee=()=>Uint8Array.from(atob(bee64),x=>x.charCodeAt(0));
function save(blob,name){const u=URL.createObjectURL(blob),a=document.createElement("a");a.href=u;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),60000)}
function wrap(s,font,size,max){const lines=[];let line="";for(const word of s.split(/\s+/)){const next=line?line+" "+word:word;if(font.widthOfTextAtSize(next,size)>max&&line){lines.push(line);line=word}else line=next}if(line)lines.push(line);return lines}
async function pdf(item){const {PDFDocument,StandardFonts,rgb}=await load("https://cdn.jsdelivr.net/npm/pdf-lib@1.17.1/dist/pdf-lib.min.js","PDFLib");const d=await PDFDocument.create(), normal=await d.embedFont(StandardFonts.Helvetica),bold=await d.embedFont(StandardFonts.HelveticaBold),italic=await d.embedFont(StandardFonts.HelveticaOblique),image=await d.embedJpg(bee()),form=d.getForm();const black=rgb(0,0,0),gray=rgb(.70,.70,.70),maroon=rgb(.46,.21,.30);d.setTitle(item.title);d.setAuthor("Deborah Kerr");
for(let n=1;n<=2;n++){const page=d.addPage([612,792]);function text(s,x,y,size,font=normal,color=black){page.drawText(s,{x,y:792-y,size,font,color})}function center(s,y,size,font=normal){text(s,(612-font.widthOfTextAtSize(s,size))/2,y,size,font)}function line(y,col=gray){page.drawLine({start:{x:54,y:792-y},end:{x:558,y:792-y},thickness:.6,color:col})}
center(item.date,40,11);center(brand,72,23,bold);center(tag,92,11);line(108);let y=134;for(const l of wrap(item.title,bold,15,504)){text(l,54,y,15,bold);y+=19}y+=10;
if(n===1){
  function paragraph(value,font,size,leading,x=54){
    for(const line of wrap(value,font,size,558-x)){
      text(line,x,y,size,font);
      y+=leading;
    }
  }
  function followUps(questions){
    for(const question of questions){
      text("•",54,y,11);
      paragraph(question,normal,11,14,66);
    }
  }
  if(Array.isArray(item.combined)){
    followUps(item.combined);
    y+=12;
  }else{
    paragraph(item.question,bold,12,16);
    y+=8;
    text(item.writingHeading,54,y,11,bold,maroon);
    y+=15;
    followUps(item.writing);
    y+=9;
    text(item.interviewHeading,54,y,11,bold,maroon);
    y+=15;
    followUps(item.interview);
    y+=7;
    paragraph(guidance,italic,10,13);
    y+=8;
  }
}
text(n===2?"The story continued":"The story",54,y,11,bold);y+=12;
if(n===1){text("Type below, or print and write by hand.",54,y,10);y+=12}
{const field=form.createTextField("story_"+n);field.enableMultiline();field.disableScrolling();field.addToPage(page,{x:54,y:100,width:504,height:692-y,font:normal,textColor:black,backgroundColor:rgb(1,1,1),borderColor:gray,borderWidth:.6});field.setFontSize(11)}
center(motto,712,11,italic);page.drawImage(image,{x:287,y:37,width:38,height:30});center(credit,767,8);text(String(n),553,767,8)}
form.updateFieldAppearances(normal);return new Blob([await d.save()],{type:"application/pdf"})}
window.memoriesDownload=async(kind,item)=>{if(kind!=="fillable")throw new Error("Unsupported download type");const name=item.iso+"_"+item.title.replace(/[^a-z0-9]+/gi,"_").replace(/_$/,"")+"_Fillable.pdf";save(await pdf(item),name)};
})();