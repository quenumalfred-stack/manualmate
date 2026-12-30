const $ = s => document.querySelector(s);
let busy = false;
const initial = $('#messages').innerHTML;
function bubble(label, text, cls) {
  const box = document.createElement('div'); box.className = `bubble ${cls}`;
  const title = document.createElement('div'); title.className = 'message-label'; title.textContent = label;
  const body = document.createElement('div'); body.textContent = text;
  box.append(title, body); $('#messages').append(box); return box;
}
async function ask(question) {
  if (busy || question.trim().length < 3) return;
  busy = true; $('#send').disabled = true; $('#clear').disabled = true; $('#mode').disabled = true;
  if ($('.welcome')) $('#messages').replaceChildren();
  bubble('YOU', question, 'user'); $('#question').value = '';
  $('#activity').textContent = 'Retrieving passages…';
  const pending = bubble('MANUALMATE', 'Looking through the reference…', 'assistant');
  try {
    const response = await fetch('/api/ask', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question,mode:$('#mode').value})});
    const data = await response.json(); if (!response.ok) throw new Error(data.error || 'Unable to answer.');
    pending.remove(); bubble(data.mode === 'demo' ? 'LOCAL EXCERPTS · NO AI GENERATION' : 'MANUALMATE · OPENAI', data.answer, 'assistant');
    const sources = document.createElement('div'); sources.className = 'sources';
    for (const source of data.sources) {
      const details = document.createElement('details'), summary = document.createElement('summary'), p = document.createElement('p'), meta = document.createElement('small');
      summary.textContent = `[${source.id}] ${source.source}`; p.textContent = source.text;
      meta.textContent = `Retrieval similarity: ${source.score} · not a confidence score`;
      details.append(summary,p,meta); sources.append(details);
    }
    $('#messages').append(sources); $('#activity').textContent = `${data.sources.length} source passages retrieved`;
  } catch (error) { pending.remove(); bubble('COULD NOT ANSWER', error.message, 'assistant error'); $('#activity').textContent = 'Try again or select the local demo.'; }
  finally { busy = false; $('#send').disabled = false; $('#clear').disabled = false; $('#mode').disabled = false; $('#messages').scrollTop = $('#messages').scrollHeight; }
}
$('#ask-form').addEventListener('submit', e => {e.preventDefault(); ask($('#question').value.trim());});
$('#question').addEventListener('keydown', e => { if(e.key === 'Enter' && !e.shiftKey){e.preventDefault(); $('#ask-form').requestSubmit();}});
$('#messages').addEventListener('click',e => {const button=e.target.closest('[data-question]');if(button) ask(button.dataset.question);});
$('#clear').addEventListener('click',()=>{if(!busy){$('#messages').innerHTML=initial;$('#activity').textContent='Answers grounded in your document';}});
$('#mode').addEventListener('change',()=>{$('#mode-help').textContent=$('#mode').value==='demo'?'Local keyword search returns source excerpts. No AI generation.':'Semantic embeddings + GPT-4o mini. Sends the question and retrieved text to OpenAI; API charges apply.';});
fetch('/api/status').then(r=>r.json()).then(data=>{$('#document-name').textContent=data.document;$('#chunks').textContent=`${data.chunks} chunks indexed`;if(!data.openai_available){$('#mode option[value="openai"]').disabled=true;}}).catch(()=>{$('#chunks').textContent='Server unavailable';});
