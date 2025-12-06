import React, {useState} from 'react';
import axios from 'axios';

export default function App(){
  const [message, setMessage] = useState('');
  const [chatReply, setChatReply] = useState('');
  const [chapterText, setChapterText] = useState('');
  const [studyPack, setStudyPack] = useState(null);

  const sendChat = async () => {
    try{
      const res = await axios.post('/api/v1/chat', {message});
      setChatReply(res.data.reply);
    }catch(e){ setChatReply('Error: '+(e.message || e)); }
  };

  const genPack = async () => {
    try{
      const form = new FormData();
      form.append('source_text', chapterText);
      const res = await axios.post('/api/v1/studypack/generate', form);
      setStudyPack(res.data);
    }catch(e){ console.error(e); alert('Failed to generate study pack'); }
  };

  return (
    <div style={{fontFamily:'sans-serif', padding:20}}>
      <h1>SurferScholar — MVP (demo)</h1>

      <section style={{marginBottom:20}}>
        <h2>Chat Tutor</h2>
        <input value={message} onChange={e=>setMessage(e.target.value)} placeholder="Ask something..." style={{width:'60%'}}/>
        <button onClick={sendChat} style={{marginLeft:8}}>Send</button>
        <div style={{marginTop:8, padding:10, background:'#f6f6f6'}}>{chatReply}</div>
      </section>

      <section>
        <h2>Generate Study Pack (paste chapter text)</h2>
        <textarea value={chapterText} onChange={e=>setChapterText(e.target.value)} rows={8} style={{width:'100%'}}/>
        <button onClick={genPack} style={{marginTop:8}}>Generate Pack</button>
        {studyPack && (
          <div style={{marginTop:12}}>
            <h3>Short Summary</h3>
            <p>{studyPack.summary_short}</p>
            <h3>Flashcards</h3>
            <ul>{studyPack.flashcards.map((f,i)=>(<li key={i}><b>{f.front}</b>: {f.back}</li>))}</ul>
            <h3>Q&A</h3>
            <ol>{studyPack.qas.map((q,i)=>(<li key={i}><b>{q.q}</b><br/>{q.a}</li>))}</ol>
          </div>
        )}
      </section>
    </div>
  );
}
