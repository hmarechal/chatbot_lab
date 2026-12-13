// Provided transport and DOM plumbing. Only exercise.js is edited by students.
const $ = (id) => document.getElementById(id);
let current, reader, locked = false, ready = false;
const requests = [];
function status(text = '', error = false) {
  $('status').textContent = text;
  $('status').classList.toggle('error', error);
}
function scrollChat() {
  $('conversation').lastElementChild?.scrollIntoView({block: 'nearest'});
}
function message(role, text = '', image = null) {
  $('empty')?.remove();
  const box = document.createElement('article');
  box.className = 'bubble ' + role;
  const label = document.createElement('strong');
  label.textContent = role === 'user' ? 'Toi' : 'Qwen';
  box.append(label);
  if (image) {
    const picture = document.createElement('img');
    picture.src = image; picture.alt = 'Image jointe au message'; picture.className = 'chat-image';
    box.append(picture);
  }
  const content = document.createElement('div');
  content.className = 'message-content';
  box.append(content); $('conversation').append(box);
  if (role === 'user') content.textContent = text;
  scrollChat();
  return {box, content, text: ''};
}
function assistant() {
  const m = message('assistant');
  const thinking = document.createElement('details');
  thinking.className = 'thinking'; thinking.hidden = true;
  const summary = document.createElement('summary'); summary.textContent = 'Réflexion en cours…';
  const reasoning = document.createElement('div'); reasoning.className = 'thinking-content';
  thinking.append(summary, reasoning); m.box.insertBefore(thinking, m.content);
  return {...m, thinking, reasoning, summary, complete: true};
}
function startTool(target, prompt) {
  const toolPanel = document.createElement('details'); toolPanel.className = 'tool-call';
  const toolSummary = document.createElement('summary'); toolSummary.textContent = 'FLUX — Génération en cours…';
  const argumentsText = document.createElement('pre');
  argumentsText.textContent = JSON.stringify({name: 'generate_image', arguments: {prompt}}, null, 2);
  toolPanel.append(toolSummary, argumentsText); target.box.append(toolPanel);
  const progressPanel = document.createElement('div'); progressPanel.className = 'generation-progress';
  const progressLabel = document.createElement('p'); progressLabel.textContent = 'Préparation des modèles et du texte…';
  const meter = document.createElement('progress'); meter.max = 4;
  meter.setAttribute('aria-label', 'Progression de la génération d’image');
  progressPanel.append(progressLabel, meter); target.box.append(progressPanel);
  Object.assign(target, {toolSummary, progressPanel, progressLabel, meter});
}
function progressText(item) {
  const labels = {queued: 'En attente…', loading: 'Chargement des modèles…', preparing: 'Préparation des modèles et du texte…',
    conditioning: 'Encodage du texte…', sampling: 'Débruitage', vae_decode: 'Décodage de l’image finale…', encoding: 'Enregistrement de l’image…'};
  const label = labels[item.stage] || item.stage || item.status;
  return label + (item.total ? ` — ${item.completed || 0}/${item.total}` : '');
}
function event(item, target = current, replay = false) {
  if (item.type === 'request') {
    if (!replay) {
      requests.push({server: item.server, payload: item.payload});
      $('request').textContent = JSON.stringify(requests, null, 2);
    }
  } else if (item.type === 'token') {
    target.text += item.text;
    target.content.innerHTML = window.renderAssistantMarkdown(target.text);
  } else if (item.type === 'thinking') {
    target.thinking.hidden = false; target.thinking.open = !replay;
    target.reasoning.textContent += item.text;
  } else if (item.type === 'tool_start') {
    startTool(target, item.prompt);
    if (!replay) status('FLUX — Génération en cours…');
  } else if (item.type === 'progress') {
    if (!replay && target.meter) {
      target.progressLabel.textContent = progressText(item);
      if (item.total) {target.meter.max = item.total; target.meter.value = item.completed || 0;}
      else target.meter.removeAttribute('value');
      status(target.progressLabel.textContent);
    }
  } else if (item.type === 'preview') {
    if (!target.preview) {
      target.preview = document.createElement('img');
      target.preview.className = 'chat-image generated-image diffusion-preview';
      target.preview.alt = 'Aperçu de diffusion'; target.box.append(target.preview);
    }
    target.preview.src = item.url;
  } else if (item.type === 'image') {
    if (target.preview) target.preview.remove();
    if (target.progressPanel) target.progressPanel.hidden = true;
    if (target.toolSummary) target.toolSummary.textContent = 'FLUX — Image générée';
    window.showGeneratedImage(target.box, item.url, item.prompt);
    target.content = document.createElement('div'); target.content.className = 'message-content';
    target.box.append(target.content); target.text = '';
  } else if (item.type === 'error' || item.type === 'cancelled') {
    target.complete = false;
    if (!replay) status(item.message || 'Requête annulée. Cet échange ne sera pas mémorisé.', true);
  }
  if (!replay) scrollChat();
}
function finish(target) {
  target.thinking.open = !target.complete;
  target.summary.textContent = target.complete ? 'Réflexion terminée' : 'Réflexion interrompue';
  if (target.progressPanel) target.progressPanel.hidden = true;
  if (!target.complete) {
    target.box.classList.add('failed');
    if (target.toolSummary) target.toolSummary.textContent = 'FLUX — Génération interrompue';
  }
}
function syncControls() {
  if ($('thinking-depth')) $('thinking-depth').disabled = locked || !$('thinking').checked;
  if ($('image-resolution')) $('image-resolution').disabled = locked || !$('image-generation').checked;
  if ($('diffusion-preview')) $('diffusion-preview').disabled = locked || !$('image-generation').checked;
}
function busy(value) {
  locked = value;
  $('send').disabled = value || !ready; $('cancel').disabled = !value || !ready;
  $('new-chat').disabled = value || !ready; $('message').disabled = value || !ready;
  for (const id of ['system-prompt', 'memory', 'thinking', 'image-generation', 'image']) {
    if ($(id)) $(id).disabled = value || !ready;
  }
  $('conversation').setAttribute('aria-busy', String(value));
  syncControls();
}
async function api(path, body = {}) {
  const response = await fetch(path, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body)});
  if (!response.ok) throw Error(await response.text());
  return response;
}
$('thinking')?.addEventListener('change', syncControls);
$('image-generation')?.addEventListener('change', syncControls);
$('composer').addEventListener('submit', async (e) => {
  e.preventDefault(); if (!ready || locked) return;
  const text = $('message').value.trim(); if (!text) return;
  busy(true); current = null; requests.length = 0; $('request').textContent = ''; status('Qwen…');
  try {
    const body = {message: text, system_prompt: $('system-prompt').value, memory_enabled: $('memory')?.checked || false,
      thinking_enabled: $('thinking')?.checked || false, thinking_budget: Number($('thinking-depth')?.value || 512),
      image_generation_enabled: $('image-generation')?.checked || false, resolution: Number($('image-resolution')?.value || 256),
      preview: $('diffusion-preview')?.checked || false, seed: 42};
    const file = $('image')?.files[0];
    if (file) {
      if (file.size > 5 * 1024 * 1024) throw Error('Image limitée à 5 Mo.');
      body.image = await new Promise((resolve, reject) => {
        const r = new FileReader(); r.onload = () => resolve(r.result); r.onerror = reject; r.readAsDataURL(file);
      });
    }
    message('user', text, body.image); current = assistant();
    const response = await api('/api/chat', body); $('message').value = ''; if ($('image')) $('image').value = '';
    reader = response.body.getReader(); const decoder = new TextDecoder(); let buffer = '';
    while (true) {
      const {done, value} = await reader.read(); if (done) break;
      buffer += decoder.decode(value, {stream: true});
      let newline;
      while ((newline = buffer.indexOf('\n')) >= 0) {
        const line = buffer.slice(0, newline); buffer = buffer.slice(newline + 1);
        if (line.trim()) event(JSON.parse(line));
      }
    }
    if (current.complete) status('Terminé.');
  } catch (error) {if (current) current.complete = false; status(error.message, true);}
  finally {if (current) finish(current); busy(false); reader = null; $('message').focus();}
});
$('message').addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) {e.preventDefault(); $('composer').requestSubmit();}
});
$('cancel').onclick = async () => {
  $('cancel').disabled = true;
  try {await api('/api/cancel'); status('Annulation demandée…');}
  catch (e) {status(e.message, true); if (locked) $('cancel').disabled = false;}
};
$('new-chat').onclick = async () => {
  try {
    await api('/api/new-chat'); $('conversation').replaceChildren();
    const empty = document.createElement('p'); empty.id = 'empty'; empty.textContent = 'Écris un message pour commencer.';
    $('conversation').append(empty); $('request').textContent = 'Aucune requête envoyée.'; status(); $('message').focus();
  } catch (e) {status(e.message, true);}
};
busy(false);
(async () => {
  try {
    const response = await fetch('/api/state'); if (!response.ok) throw Error(await response.text());
    const state = await response.json();
    for (const turn of state.messages) {
      message('user', turn.user, turn.input_image);
      const target = assistant();
      for (const item of turn.events) if (!['preview', 'progress'].includes(item.type)) event(item, target, true);
      finish(target);
    }
    ready = true; busy(false); $('message').focus();
  } catch (e) {status(e.message, true);}
})();
