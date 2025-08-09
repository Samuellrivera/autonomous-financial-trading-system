import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import axios from 'axios';

function App(){
  const [status, setStatus] = useState({});
  const [metrics, setMetrics] = useState({nav:[], ts:[]});

  useEffect(()=>{
    const id = setInterval(async ()=>{
      try{
        const s = await axios.get('http://localhost:8000/status');
        setStatus(s.data);
        const m = await axios.get('http://localhost:8000/metrics');
        setMetrics(m.data);
      }catch(e){}
    }, 1000);
    return ()=> clearInterval(id);
  },[]);

  return <div style={{fontFamily:'sans-serif', padding:20}}>
    <h1>Autonomous Financial Trading Dashboard</h1>
    <h3>Positions</h3>
    <pre>{JSON.stringify(status.positions, null, 2)}</pre>
    <h3>Cash</h3>
    <pre>{status.cash}</pre>
    <h3>Latest Prices</h3>
    <pre>{JSON.stringify(status.latest_prices, null, 2)}</pre>
    <h3>NAV (last 10)</h3>
    <pre>{JSON.stringify(metrics.nav?.slice(-10), null, 2)}</pre>
  </div>
