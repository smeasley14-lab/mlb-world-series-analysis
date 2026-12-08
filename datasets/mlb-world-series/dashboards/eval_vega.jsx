// Vega-Lite implementation of the shared model-evaluation query.
// This component is reference source; the working public dashboard renders
// Vega-Lite in docs/app.js. Verify Malloyyo custom component registration locally.
import React from 'react';
import { VegaChart } from '@malloyyo/dashboard';
export default function EvalVega({ data = [] }) {
  const values = data.flatMap(r => [
    { season: String(r.season), model: 'Model A', recall: Number(r.model_a_top_two_recall) },
    { season: String(r.season), model: 'Model B', recall: Number(r.model_b_top_two_recall) }
  ]);
  const spec = { $schema:'https://vega.github.io/schema/vega-lite/v5.json',
    data:{values}, mark:'bar', encoding:{
      x:{field:'season',type:'nominal',title:'Holdout season'},
      xOffset:{field:'model'},
      y:{field:'recall',type:'quantitative',title:'Top-two finalist recall',scale:{domain:[0,1]}},
      color:{field:'model',type:'nominal'},
      tooltip:[{field:'season'},{field:'model'},{field:'recall',format:'.0%'}]
    }};
  return <VegaChart spec={spec} />;
}
