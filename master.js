'use strict';
(() => {
  const $ = id => document.getElementById(id);
  const text = id => $(id).value.trim();
  const menu = document.querySelector('.menu');
  const nav = $('nav');
  const compact = matchMedia('(max-width: 960px)');
  function toggle(open) {
    menu.hidden = !compact.matches;
    menu.setAttribute('aria-expanded', String(open));
    nav.hidden = compact.matches && !open;
  }
  toggle(false);
  menu.onclick = () => toggle(nav.hidden);
  compact.addEventListener('change', () => toggle(false));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && compact.matches && !nav.hidden) { toggle(false); menu.focus(); }
  });
  document.addEventListener('click', e => {
    if (!e.target.closest('.bar') || e.target.closest('#nav a')) toggle(false);
  });
  const dialog = document.querySelector('dialog');
  if (typeof dialog.showModal === 'function') {
    document.querySelectorAll('[data-title]').forEach(a => a.onclick = e => {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      const img = new Image();
      img.src = a.href;
      img.alt = a.querySelector('img')?.alt || a.dataset.title;
      $('light-title').textContent = a.dataset.title;
      $('light-content').replaceChildren(img);
      dialog.showModal();
    });
    $('dismiss').onclick = () => dialog.close();
    dialog.onclick = e => { if(e.target === dialog) dialog.close(); };
  }

  function whatsapp(msg) {
    const url = new URL(document.querySelector('.socials a').href);
    url.searchParams.set('text',msg);
    return url.href;
  }
  const brief = $('brief');
  if (brief) {
    const subject = new URLSearchParams(location.search).get('assunto') || '';
    const select = $('need');
    if ([...select.options].some(o => o.value === subject)) select.value = subject;
    else if (subject.startsWith('Quadro — ')) {
      select.value = 'Quadros';
      $('idea').value = 'Quero consultar a impressão do quadro “' + subject.slice(9,120) + '”.';
    } else if (subject === 'Pesquisa de mercado') select.value = 'inteligência';
    const greeting = () => 'Olá, anim4ll! Gostaria de uma conversa online gratuita. ' +
      (select.value ? 'Assunto: '+select.selectedOptions[0].label.toLowerCase()+'.' : 'Preciso de orientação para começar.');
    const update = () => {
      brief.querySelectorAll('[data-match]').forEach(a => a.hidden = a.dataset.match !== select.value);
      $('direct').href = whatsapp(greeting() + (select.value === 'Quadros' && text('idea') ? ' '+text('idea') : ''));
    };
    select.onchange = update;
    $('idea').oninput = update;
    update();
    brief.onsubmit = e => {
      e.preventDefault();
      const msg = [greeting(),text('idea'),text('deadline') && 'Prazo: '+text('deadline')].filter(Boolean).join('\n');
      location.assign(whatsapp(msg));
    };
    brief.hidden = false;
  }

  let summary = '';
  for (const btn of document.querySelectorAll('[data-copy]')) {
    const source = $(btn.dataset.copy);
    const status = btn.closest('aside').querySelector('[role=status]');
    btn.onclick = async () => {
      try {
        await navigator.clipboard.writeText(source.value || summary);
        status.textContent = 'Texto copiado.';
      } catch {
        if (source.select) { source.focus(); source.select(); }
        else {
          const r = document.createRange();
          r.selectNodeContents(source);
          getSelection().removeAllRanges();
          getSelection().addRange(r);
        }
        status.textContent = 'Selecione Copiar no seu dispositivo.';
      }
    };
  }
  const calc = $('calc');
  if (calc) {
    const fields = [...calc.querySelectorAll('[data-price]')];
    const copy = document.querySelector('[data-copy]');
    const money = n => n.toLocaleString('pt-BR',{style:'currency',currency:'BRL'});
    const recalc = () => {
      const counts = Object.fromEntries(fields.map(i => [i.id,Number(i.value)]));
      const invalid = fields.some(i => !i.validity.valid);
      const morePacks = Math.floor(counts.arte/10);
      counts.arte %= 10;
      counts.pacote += morePacks;
      const notes = [];
      let total = 0;
      for (const field of fields) {
        const count = counts[field.id];
        if (!count) continue;
        const value = Number(field.dataset.price);
        const label = field.labels[0].firstChild.textContent;
        total += value * count;
        notes.push(count+' × '+label+' · '+money(value*count));
      }
      $('total').textContent = invalid ? 'Revise os itens' : money(total);
      if (invalid) notes.splice(0, notes.length, 'Use quantidades inteiras de 0 a 9.999.');
      if (!total && !invalid) notes.push('Adicione um serviço para ver o resumo.');
      if (morePacks && !invalid) notes.push('Preço de pacote aplicado às artes em grupos de dez.');
      $('details').replaceChildren(...notes.map(n => {
        const p = document.createElement('p'); p.textContent = n; return p;
      }));
      summary = notes.join('\n')+'\nEstimativa: '+money(total)+' (sujeita à avaliação técnica).';
      copy.disabled = !total || invalid;
      $('sendquote').href = total && !invalid ? whatsapp('Olá, anim4ll! Pode conferir este orçamento?\n'+summary) : '/contato/';
      document.querySelector('aside [role=status]').textContent = '';
    };
    calc.onsubmit = e => { e.preventDefault(); recalc(); };
    calc.oninput = recalc;
    calc.onreset = () => requestAnimationFrame(recalc);
    $('sample').onclick = () => {
      fields.forEach(i => i.value = ({arte:2,simples:20,visita:1})[i.id] || 0);
      recalc();
    };
    $('quotes').hidden = false;
    recalc();
  }
  const promptForm = $('prompt');
  if (promptForm) {
    const result = $('result'), copy = document.querySelector('[data-copy]');
    promptForm.onsubmit = e => {
      e.preventDefault();
      if (!text('goal')) { $('goal').focus(); return; }
      result.value = [
        'Crie uma peça de divulgação no formato '+text('format')+'.',
        'Objetivo: divulgar '+text('goal')+'.',
        text('who') && 'Público: '+text('who'),
        text('style') && 'Estilo e cores: '+text('style'),
        text('fixed') && 'Use estas informações exatamente como fornecidas: '+text('fixed'),
        text('limits') && 'Restrições: '+text('limits'),
        'Preserve os arquivos originais e a identidade da marca. Não invente produtos, preços, datas ou contatos. Se faltar uma informação essencial, pergunte antes de concluir.'
      ].filter(Boolean).join('\n');
      copy.disabled = false;
      result.focus();
    };
    result.oninput = () => copy.disabled = !result.value.trim();
    promptForm.oninput = () => { result.value = ''; copy.disabled = true; };
    $('builder').hidden = false;
  }

  const form = $('invite');
  if (form) {
    const canvas = $('poster'), ctx = canvas.getContext('2d');
    const themes = {violet:['#462275','#fff0db','#ff9772'],green:['#104d4e','#f8f3df','#cadf5d'],black:['#1f1b22','#fff5e6','#ff904f']};
    const status = form.querySelector('[role=status]');
    function block(str, y, size, limit, face, color) {
      let lines, step;
      do {
        ctx.font = face.replace('SIZE',String(size));
        step = size*1.15;
        lines = [''];
        for (const word of str.split(/\s+/)) {
          let i = lines.length-1;
          const option = (lines[i]+' '+word).trim();
          if (ctx.measureText(option).width <= 882) { lines[i]=option; continue; }
          if (lines[i]) { lines.push(''); i++; }
          for (const ch of word) {
            if (ctx.measureText(lines[i]+ch).width > 882) { lines.push(''); i++; }
            lines[i] += ch;
          }
        }
        size -= 2;
      } while (step*lines.length > limit && size>16);
      ctx.fillStyle = color;
      lines.forEach((line,i) => ctx.fillText(line,540,y+(i-(lines.length-1)/2)*step,890));
    }
    function draw(){
      const [bg,fg,accent]=themes[text('palette')];
      ctx.fillStyle=bg;ctx.fillRect(0,0,1080,1350);
      ctx.strokeStyle=accent; ctx.lineWidth=3;
      ctx.strokeRect(44,44,992,1262);
      for (let i=0;i<10;i++) {
        ctx.beginPath(); ctx.ellipse(540,199,80,33,i*Math.PI/10,0,Math.PI*2);ctx.stroke();
      }
      ctx.textAlign='center'; ctx.textBaseline='middle';
      const regular='500 SIZEpx Inter, sans-serif', serif='400 SIZEpx Garamond, serif';
      block('VOCÊ É NOSSO CONVIDADO',350,32,60,regular,accent);
      block(text('event')||'Nome do evento',565,128,312,serif,fg);
      ctx.fillStyle=accent;ctx.fillRect(435,760,210,3);
      block(text('when')||'Data e horário',874,51,155,regular,accent);
      block(text('place')||'Local',1030,41,153,regular,fg);
      block(text('rsvp'),1200,34,125,regular,fg);
    }
    const saved = $('download');
    const png = saved.querySelector('img');
    const link = saved.querySelector('a');
    form.oninput = () => {
      saved.hidden = true;
      canvas.hidden = false;
      draw();
      status.textContent='';
    };
    form.onsubmit = async e => {
      e.preventDefault();
      for (const id of ['event','when','place']) {
        if (!text(id)) { $(id).focus();status.textContent='Preencha os campos obrigatórios.'; return; }
      }
      await document.fonts.ready;
      draw();
      const data = canvas.toDataURL('image/png');
      png.src = data;
      link.href = data;
      canvas.hidden = true;
      saved.hidden = false;
      status.textContent='PNG pronto. Se o download não começar, toque e segure a imagem para salvá-la ou use o link abaixo.';
      link.click();
    };
    $('invitation').hidden=false;
    draw();
    Promise.allSettled([document.fonts.load('400 90px Garamond'),document.fonts.load('500 40px Inter')]).then(draw);
  }
})();
