import React, {useEffect, useState} from 'react';
import axios from 'axios';

function App(){
  const [packets, setPackets] = useState([]);
  const [stats, setStats] = useState(null);
  const [logs, setLogs] = useState([]);

  useEffect(()=>{
    fetchPackets();
    fetchStats();
    fetchLogs();
    const t1 = setInterval(fetchPackets, 2000);
    const t2 = setInterval(fetchStats, 3000);
    const t3 = setInterval(fetchLogs, 2000);
    return ()=>{ clearInterval(t1); clearInterval(t2); clearInterval(t3); }
  },[]);

  async function fetchPackets(){
    try{
      const r = await axios.get('http://localhost:5001/packets?n=20');
      setPackets(r.data.reverse());
    }catch(e){}
  }
  async function fetchStats(){
    try{
      const r = await axios.get('http://localhost:5002/stats');
      setStats(r.data);
    }catch(e){}
  }
  async function fetchLogs(){
    try{
      const r = await axios.get('http://localhost:5003/logs/recent');
      setLogs(r.data.logs || []);
    }catch(e){}
  }

  return (
    <div style={{fontFamily:'Arial, sans-serif', padding:20}}>
      <h1>Network Sniffer Dashboard</h1>
      <div style={{display:'flex', gap:20}}>
        <div style={{flex:1}}>
          <h2>Live packets</h2>
          <div style={{maxHeight:400, overflow:'auto', background:'#f4f4f4', padding:10}}>
            {packets.map(p=>(
              <div key={p.id} style={{padding:6, borderBottom:'1px solid #ddd'}}>
                <strong>{p.proto}</strong> {p.src} → {p.dst} len={p.len}
                <div style={{fontSize:11, color:'#555'}}>{new Date(p.ts*1000).toLocaleString()}</div>
              </div>
            ))}
          </div>
        </div>
        <div style={{width:360}}>
          <h2>Stats</h2>
          {stats ? (
            <div>
              <div>Total packets: {stats.total_packets}</div>
              <div><strong>Protocols</strong>
                <ul>
                  {Object.entries(stats.protocols || {}).map(([k,v])=><li key={k}>{k}: {v}</li>)}
                </ul>
              </div>
              <div><strong>Top src</strong>
                <ol>
                  {(stats.top_src || []).map(([ip,c])=> <li key={ip}>{ip} ({c})</li>)}
                </ol>
              </div>
            </div>
          ) : <div>Loading...</div>}
          <h3>Recent logs</h3>
          <div style={{maxHeight:200, overflow:'auto', background:'#fff', padding:8, border:'1px solid #eee'}}>
            {logs.map((l,i)=>(<div key={i} style={{fontSize:12, borderBottom:'1px dashed #eee'}}>{l}</div>))}
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
