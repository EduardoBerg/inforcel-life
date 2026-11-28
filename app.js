(async function () {
  const $ = (id) => document.getElementById(id);
  const brl = (v) => v.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const lista = (v) => (Array.isArray(v) ? v : v ? [v] : []);
  const plain = (s) => String(s).normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();

  // bolinhas de cor (o nome da cor sempre aparece escrito ao lado)
  const CORES = {
    preto: "#1b1d21", branco: "#f1f1ee", azul: "#3b6fd4", verde: "#3f9a63", roxo: "#7a4cb8",
    rosa: "#f08fb0", prata: "#c8ccd2", silver: "#c8ccd2", dourado: "#d8b05a", gold: "#d8b05a",
    laranja: "#ef7f3a", amarelo: "#f2cf4a", cinza: "#8a9096", marrom: "#7a5638", lavanda: "#b9a3e3",
    lilas: "#c4a5e6", natural: "#b6ad9f", desert: "#c7a67a", bordo: "#7a1f3d",
  };
  const corHex = (nome) => CORES[plain(nome)] || "#b8bec6";

  const ZAP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.04 2a9.9 9.9 0 0 0-8.5 14.97L2 22l5.19-1.36A9.9 9.9 0 1 0 12.04 2Zm0 1.8a8.1 8.1 0 1 1-4.3 14.96l-.31-.19-3.08.8.82-3-.2-.32A8.1 8.1 0 0 1 12.04 3.8Zm-3.2 3.9c-.17 0-.45.06-.69.32-.24.26-.9.88-.9 2.15s.92 2.5 1.05 2.67c.13.17 1.8 2.88 4.44 3.92 2.2.87 2.65.7 3.13.65.48-.04 1.54-.63 1.76-1.24.22-.6.22-1.13.15-1.24-.06-.11-.24-.17-.5-.3-.26-.13-1.54-.76-1.78-.85-.24-.09-.41-.13-.59.13-.17.26-.67.85-.82 1.02-.15.17-.3.2-.57.07-.26-.13-1.1-.4-2.1-1.3-.77-.69-1.3-1.55-1.45-1.8-.15-.26-.02-.4.11-.53.12-.12.26-.3.39-.45.13-.15.17-.26.26-.43.09-.17.04-.33-.02-.46-.07-.13-.58-1.4-.8-1.9-.2-.5-.42-.43-.58-.44Z"/></svg>';

  let cfg, produtos;
  try {
    [cfg, produtos] = await Promise.all([
      fetch("config.json").then((r) => r.json()),
      fetch("produtos.json").then((r) => r.json()),
    ]);
  } catch (e) {
    $("catalogo").textContent = "Não foi possível carregar o catálogo agora. Tente novamente em instantes.";
    return;
  }

  /* ---------- cabeçalho, rodapé, avisos ---------- */
  document.title = `${cfg.nome} | Celulares novos e seminovos`;
  $("nome-loja").textContent = cfg.nome;
  $("slogan").textContent = cfg.slogan || "";
  $("garantia").textContent = cfg.garantia || "";
  // o endereço completo aparece na seção "Loja e contato"; no rodapé só quando ela não existir
  $("empresa").textContent = [cfg.razao_social, cfg.cnpj && "CNPJ " + cfg.cnpj, !cfg.mapa && cfg.endereco].filter(Boolean).join(" · ");
  if (cfg.instagram) {
    const ig = document.createElement("a");
    ig.href = cfg.instagram; ig.target = "_blank"; ig.rel = "noopener"; ig.textContent = "Instagram";
    $("empresa").append($("empresa").textContent ? " · " : "", ig);
  }
  /* ---------- loja e contato ---------- */
  if (cfg.endereco || cfg.telefone) {
    const linhas = [];
    if (cfg.endereco) {
      const end = cfg.mapa
        ? `<a href="${esc(cfg.mapa)}" target="_blank" rel="noopener">${esc(cfg.endereco)}</a>`
        : esc(cfg.endereco);
      linhas.push(`<p><strong>Endereço</strong><br>${end}</p>`);
    }
    if (cfg.telefone) {
      const tel = String(cfg.telefone).replace(/\D/g, "");
      linhas.push(`<p><strong>Telefone e WhatsApp</strong><br><a href="tel:+55${esc(tel)}">${esc(cfg.telefone)}</a></p>`);
    }
    if (cfg.horario) linhas.push(`<p><strong>Horário</strong><br>${esc(cfg.horario)}</p>`);
    $("loja-dados").innerHTML = linhas.join("");
    $("loja").hidden = false;
    const g = cfg.google;
    if (g && g.nota) {
      const dep = lista(g.depoimentos).map((d) =>
        `<blockquote><p>${esc(d.texto)}</p><footer>${esc(d.nome)}, avaliação no Google</footer></blockquote>`).join("");
      $("loja-google").innerHTML =
        `<p class="nota"><strong>${esc(g.nota)}</strong> de 5 no Google` +
        (g.avaliacoes ? ` · ${esc(g.avaliacoes)} avaliações` : "") +
        (g.link ? ` · <a href="${esc(g.link)}" target="_blank" rel="noopener">ver no Google Maps</a>` : "") +
        `</p>${dep}`;
      $("loja-google").hidden = false;
    }
  }

  const avisos = lista(cfg.avisos);
  if (avisos.length) {
    $("avisos").hidden = false;
    $("avisos").innerHTML = avisos.map((a) => `<li>${esc(a)}</li>`).join("");
  }

  // o topo mostra a data mais nova; seção com tabela mais velha avisa a própria data no resumo
  const diaNum = (d) => { const [dd, mm, aa] = String(d).split("/"); return Number(`${aa}${mm}${dd}`) || 0; };
  const todas = [...new Set(produtos.map((p) => p.tabela).filter(Boolean))].sort((a, b) => diaNum(b) - diaNum(a));
  const maisNova = todas[0];
  if (maisNova) $("atualizado").textContent = `Preços atualizados em ${maisNova}.`;

  const waBase = "https://wa.me/" + String(cfg.whatsapp).replace(/\D/g, "");
  $("wa-topo").href = waBase + "?text=" + encodeURIComponent(`Olá! Vim pelo site da ${cfg.nome} e gostaria de ver os aparelhos disponíveis.`);

  /* ---------- números do topo ---------- */
  // acessório (caneta) não conta como aparelho nem como "preço mais baixo"
  const livres = produtos.filter((p) => p.disponivel && !p.acessorio);
  const stats = [];
  if (livres.length) {
    stats.push([String(livres.length), "aparelhos disponíveis"]);
    stats.push([brl(Math.min(...livres.map((p) => p.preco))), "preço mais baixo"]);
  }
  if (cfg.google && cfg.google.nota) stats.push([`${cfg.google.nota} ★`, `${cfg.google.avaliacoes || ""} avaliações no Google`.trim()]);
  $("hero-stats").innerHTML = stats.map(([n, t]) => `<li><strong>${esc(n)}</strong><span>${esc(t)}</span></li>`).join("");

  /* ---------- ordenação ---------- */
  // modelo sem número no nome (ex.: iPhone Duo) é linha nova: vai para o topo dos "recentes"
  const numeroDe = (m) => { const n = m.match(/\d+/); return n ? parseFloat(n[0]) : 1000; };
  const pesoModelo = (m) => (/pro max|ultra/i.test(m) ? 4 : /pro/i.test(m) ? 3 : /plus|air/i.test(m) ? 2 : /e$/i.test(m) ? 0 : 1);
  const recencia = (m) => numeroDe(m) * 10 + pesoModelo(m);
  const gb = (mem) => {
    const n = parseFloat(mem) || 0;
    return /tb/i.test(mem) ? n * 1024 : n;
  };

  /* ---------- categoria de cada produto ---------- */
  const categorias = lista(cfg.categorias);
  // sem "tipo" é celular: tablet de Xiaomi/Redmi/Poco não entra na seção de celulares da marca
  const pertence = (p, c) =>
    lista(c.filtro.marca).includes(p.marca) && (!c.filtro.condicao || c.filtro.condicao === p.condicao) &&
    (c.filtro.tipo || "celular") === (p.tipo || "celular");

  /* ---------- render ---------- */
  function linhaHTML(p, cat) {
    const cores = lista(p.cores);
    const ocultas = lista(cat.ocultar_notas);
    const etiquetas = [];
    if (p.destaque) etiquetas.push('<span class="etq destaque">Destaque</span>');
    if (p.bateria) etiquetas.push(`<span class="etq">Bateria ${esc(p.bateria)}</span>`);
    if (p.nfc) etiquetas.push('<span class="etq">NFC</span>');
    for (const n of lista(p.notas)) {
      if (ocultas.includes(n)) continue;
      const alerta = /caixa aberta|sem carregador/i.test(n) ? " alerta" : "";
      etiquetas.push(`<span class="etq${alerta}">${esc(n)}</span>`);
    }
    const nomeZap = [p.modelo, p.memoria].filter(Boolean).join(" ") + (p.ram ? " com " + p.ram + " de RAM" : "");
    const msg = `Olá! Tenho interesse no ${nomeZap} ${p.condicao === "Novo" ? "novo" : "seminovo"}` +
      (cores.length ? ` (cor: ${cores.join(" ou ")})` : "") + ` por ${brl(p.preco)}. Ainda está disponível?`;
    return `<li class="linha ${p.disponivel ? "" : "vendido"}">
      <div class="info">
        <p class="mem">${esc(p.memoria || p.descricao || "")}${p.ram ? ` <span>${esc(p.ram)} de RAM</span>` : ""}</p>
        <p class="cores">${cores.map((c) => `<span class="cor"><i style="--c:${corHex(c)}"></i>${esc(c)}</span>`).join("")}</p>
        ${etiquetas.length ? `<p class="extras">${etiquetas.join("")}</p>` : ""}
      </div>
      <div class="compra">
        <span class="preco">${brl(p.preco)}</span>
        <a class="btn comprar" target="_blank" rel="noopener" href="${waBase}?text=${encodeURIComponent(msg)}" aria-label="${p.disponivel ? "Comprar " + esc(nomeZap) + " pelo WhatsApp" : "Vendido"}">${p.disponivel ? ZAP + "Comprar" : "Vendido"}</a>
      </div>
    </li>`;
  }

  function render() {
    const q = plain($("busca").value.trim());
    const mem = $("f-mem").value;

    const palavras = q.split(/\s+/).filter(Boolean);
    const passa = (p) => {
      if (mem && p.memoria !== mem) return false;
      if (!palavras.length) return true;
      const texto = plain(`${p.marca} ${p.modelo} ${p.memoria} ${p.ram || ""} ${lista(p.cores).join(" ")} ${p.tipo || ""} ${p.descricao || ""}`);
      return palavras.every((w) => texto.includes(w));
    };

    let total = 0;
    const chips = [];
    const secoes = [];

    for (const cat of categorias) {
      const itens = produtos.filter((p) => pertence(p, cat) && passa(p));
      if (!itens.length) continue;
      total += itens.length;

      const porModelo = new Map();
      for (const p of itens) {
        if (!porModelo.has(p.modelo)) porModelo.set(p.modelo, []);
        porModelo.get(p.modelo).push(p);
      }
      const modelos = [...porModelo.entries()].map(([nome, vars]) => {
        vars.sort((a, b) => gb(a.memoria) - gb(b.memoria) || a.preco - b.preco);
        return { nome, marca: vars[0].marca, tela: vars[0].tela, acessorio: vars.every((v) => v.acessorio), vars,
          minimo: Math.min(...vars.filter((v) => v.disponivel).map((v) => v.preco), Infinity) };
      });
      // acessórios vão para o fim da seção, mesmo sendo mais baratos
      modelos.sort((a, b) => a.acessorio - b.acessorio ||
        (cat.ordem === "preco"
          ? a.minimo - b.minimo || a.nome.localeCompare(b.nome, "pt-BR")
          : recencia(b.nome) - recencia(a.nome) || a.minimo - b.minimo));

      // "a partir de" da seção é de aparelho; a caneta só conta se a busca achar só ela
      const aparelhos = itens.filter((p) => p.disponivel && !p.acessorio);
      const menor = Math.min(...(aparelhos.length ? aparelhos : itens.filter((p) => p.disponivel)).map((p) => p.preco), Infinity);
      const datasCat = [...new Set(itens.map((p) => p.tabela).filter(Boolean))];
      const dataCat = datasCat.length && !datasCat.includes(maisNova) ? datasCat.join(", ") : "";
      chips.push(`<li><a href="#cat-${esc(cat.id)}" data-alvo="cat-${esc(cat.id)}">${esc(cat.chip || cat.titulo)} <small aria-hidden="true">${modelos.length}</small><span class="sr">, ${modelos.length} ${modelos.length === 1 ? "modelo" : "modelos"}</span></a></li>`);

      secoes.push(`<section class="categoria" id="cat-${esc(cat.id)}" aria-labelledby="t-${esc(cat.id)}">
        <header>
          <h2 id="t-${esc(cat.id)}">${esc(cat.titulo)}</h2>
          <p class="resumo">${modelos.length} ${modelos.length === 1 ? "modelo" : "modelos"}${menor !== Infinity ? `, a partir de ${brl(menor)}` : ""}${dataCat ? ` · preços de ${esc(dataCat)}` : ""}</p>
          ${cat.nota ? `<p class="nota">${esc(cat.nota)}</p>` : ""}
        </header>
        <ul class="modelos">
          ${modelos.map((m) => `<li class="modelo">
            <header>
              ${m.marca ? `<span class="fab">${esc(m.marca)}</span>` : ""}
              <h3>${esc(m.nome)}</h3>
              ${m.tela ? `<p class="ficha">Tela de ${esc(m.tela)}</p>` : ""}
              ${m.vars.length > 1 && m.minimo !== Infinity ? `<p class="desde">a partir de ${brl(m.minimo)}</p>` : ""}
            </header>
            <ul class="variantes">${m.vars.map((p) => linhaHTML(p, cat)).join("")}</ul>
          </li>`).join("")}
        </ul>
      </section>`);
    }

    $("chips").innerHTML = chips.join("");
    $("catalogo").innerHTML = secoes.join("");
    $("vazio").hidden = total > 0;
    revelar();
    marcarAtiva(false);
  }

  /* cartões entram ao aparecer na tela; sem script ou com "reduzir movimento" ficam parados e visíveis */
  const semMovimento = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!semMovimento) document.documentElement.classList.add("js");
  const vigia = !semMovimento && "IntersectionObserver" in window
    ? new IntersectionObserver((es) => {
        es.forEach((e, i) => {
          if (!e.isIntersecting) return;
          e.target.style.transitionDelay = Math.min(i, 4) * 70 + "ms";
          e.target.classList.add("vis");
          vigia.unobserve(e.target);
        });
      }, { rootMargin: "0px 0px -8% 0px" })
    : null;
  function revelar() {
    document.querySelectorAll(".modelo").forEach((el) => (vigia ? vigia.observe(el) : el.classList.add("vis")));
  }

  /* brilho que acompanha o mouse dentro do cartão */
  if (matchMedia("(hover: hover) and (pointer: fine)").matches) {
    $("catalogo").addEventListener("pointermove", (ev) => {
      const el = ev.target.closest && ev.target.closest(".modelo");
      if (!el) return;
      const r = el.getBoundingClientRect();
      el.style.setProperty("--mx", ev.clientX - r.left + "px");
      el.style.setProperty("--my", ev.clientY - r.top + "px");
    }, { passive: true });
  }

  /* chip da categoria que está na tela; a barra acompanha, só na horizontal */
  const reduzMovimento = matchMedia("(prefers-reduced-motion: reduce)");
  let ativa = null;
  function marcarAtiva(rolar) {
    const secoes = [...document.querySelectorAll(".categoria")];
    let atual = secoes[0];
    for (const s of secoes) if (s.getBoundingClientRect().top <= 120) atual = s;
    const id = atual ? atual.id : null;
    if (id === ativa && !rolar) {
      const ja = document.querySelector(`#chips a[data-alvo="${id}"]`);
      if (ja) ja.setAttribute("aria-current", "true");
      return;
    }
    ativa = id;
    for (const a of document.querySelectorAll("#chips a")) {
      const eh = a.dataset.alvo === id;
      if (eh) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
      if (eh && rolar !== false) {
        const barra = $("chips");
        const alvo = a.offsetLeft - (barra.clientWidth - a.offsetWidth) / 2;
        barra.scrollTo({ left: Math.max(0, alvo), behavior: reduzMovimento.matches ? "auto" : "smooth" });
      }
    }
  }
  let quadro = 0;
  addEventListener("scroll", () => {
    if (quadro) return;
    quadro = requestAnimationFrame(() => { quadro = 0; marcarAtiva(true); });
  }, { passive: true });

  $("busca").addEventListener("input", render);
  $("f-mem").addEventListener("input", render);
  render();
})();
