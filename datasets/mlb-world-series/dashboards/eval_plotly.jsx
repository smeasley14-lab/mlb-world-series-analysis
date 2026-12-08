// Plotly implementation of the same season-level model evaluation.
// Requires npm install plotly.js-dist-min in a Malloyyo component build.
import React, {useEffect,useRef} from 'react';
import Plotly from 'plotly.js-dist-min';
export default function EvalPlotly({ data = [] }) {
  const ref=useRef(null);
  useEffect(()=>{if(!ref.current)return;
    Plotly.react(ref.current,[
      {type:'bar',name:'Model A',x:data.map(r=>String(r.season)),y:data.map(r=>r.model_a_top_two_recall)},
      {type:'bar',name:'Model B',x:data.map(r=>String(r.season)),y:data.map(r=>r.model_b_top_two_recall)}
    ],{barmode:'group',yaxis:{title:'Top-two finalist recall',range:[0,1]},xaxis:{title:'Holdout season'},margin:{t:20}});
    return ()=>Plotly.purge(ref.current);
  },[data]);return <div ref={ref} style={{width:'100%',height:340}}/>;
}
