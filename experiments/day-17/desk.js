if(labs.length===10){
 const rack=$('#rack');
 rack.innerHTML=rep(5,k=>'<button data-track="'+k+'" aria-pressed="false">0'+(k+1)+' / '+labs[k*2].group+'</button>');
 let selected=-1;
 function select(k){
 selected=k===selected?-1:k;
 [...rack.children].forEach((v,i)=>v.setAttribute('aria-pressed',i===selected));
 [...$('#gallery').children].forEach((v,i)=>v.hidden=selected!==-1&&(i>>1)!==selected);
 $('#gallery').classList.toggle('isolated',selected!==-1);
 }
 rack.onclick=e=>{if(e.target.dataset.track!==undefined)select(+e.target.dataset.track)};
 $('#all').onclick=()=>select(-1)
}
