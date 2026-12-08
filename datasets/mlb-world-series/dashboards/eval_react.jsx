// React implementation of the exact same season-level model evaluation.
// Working public React table is in docs/app.js.
import React from 'react';
export default function EvalReact({ data = [] }) {
  return <div style={{overflowX:'auto'}}><table>
    <thead><tr><th>Season</th><th>Actual finalists</th><th>Model A hits</th><th>Model B hits</th><th>Model A recall</th><th>Model B recall</th></tr></thead>
    <tbody>{data.map(r=><tr key={r.season}>
      <td>{r.season}</td><td>{r.holdout_finalists}</td><td>{r.model_a_hits}</td><td>{r.model_b_hits}</td>
      <td>{(100*r.model_a_top_two_recall).toFixed(0)}%</td><td>{(100*r.model_b_top_two_recall).toFixed(0)}%</td>
    </tr>)}</tbody></table></div>;
}
