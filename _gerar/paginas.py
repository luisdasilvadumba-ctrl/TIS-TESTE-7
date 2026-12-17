#!/usr/bin/env python3
"""Gera as páginas interiores do site a partir do sitemap (01.12.2026).

Correr na raiz do projecto:  python3 _gerar/paginas.py
As páginas geradas são reescritas: alterar os textos aqui, não no HTML.
A página inicial (index.html) NÃO é gerada.

Textos: revisão de UX writing de 17.12.2026 (ver Textos_Paginas_Internas_TIS.md).
Os pontos ainda por decidir estão marcados no código com  # A CONFIRMAR:  e, no site, usam uma
formulação neutra que não promete regras que ainda não existem.
"""
import re
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
INICIO = (RAIZ / "index.html").read_text(encoding="utf-8")
LOGO = re.search(r'<svg class="brand__logo".*?</svg>', INICIO, re.S).group(0)
SETA = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

MENU = [("incubadora/", "A Incubadora"), ("programas/", "Programas"), ("oportunidades/", "Oportunidades"),
        ("parcerias/", "Empresas e parceiros"), ("impacto/", "Projectos e impacto")]

# ---------- Chamadas (conteúdo fictício). Datas em hora de Angola (+01:00). ----------
CHAMADAS = [
    dict(slug="desafio-piloto-pme", nome="Fast Track: Soluções digitais para PME", via="Fast Track",
         abre="2026-12-01T09:00:00+01:00", fecha="2027-02-28T17:00:00+01:00",
         abre_txt="1 Dez 2026 · 09:00", fecha_txt="28 Fev 2027 · 17:00",
         abertura="Teste com PME angolanas uma solução digital que simplifique vendas, stock ou cobranças.",
         publico="Equipas em Angola com um produto que já funciona",
         objectivo="Muitas PME angolanas ainda gerem vendas, stock e cobranças em papel ou em folhas de cálculo dispersas. Esta chamada procura soluções digitais que já funcionem e que possam ser testadas numa prova de conceito (piloto) com uma PME real.",
         descricao="Chamada para equipas com um produto que funciona: teste-o com PME angolanas numa prova de conceito acompanhada pela TIS.",
         criterios=["Pelo menos uma pessoa responsável pelo produto.", "Um produto que já funciona e que possamos ver (ligação, vídeo ou demonstração presencial).",
                    "Um problema de PME identificado e um público-alvo claro.", "Disponibilidade para um piloto acordado com a organização."],
         apoio=["Mentoria e engenharia da TIS durante o piloto.", "Ligação à PME que acolhe o piloto."],
         compromissos=["Participar nas sessões de acompanhamento.", "Partilhar os resultados do teste, com data e fonte."],
         etapas=[("1 Dez 2026", "Abertura das candidaturas"), ("28 Fev 2027", "Fecho das candidaturas"), ("Março 2027", "Análise pela equipa"), ("Abril 2027", "Início dos pilotos")]),
    dict(slug="incubacao-turma-2027", nome="Incubação: primeira turma de 2027", via="Incubação",
         abre="2027-03-15T09:00:00+01:00", fecha="2027-04-30T17:00:00+01:00",
         abre_txt="15 Mar 2027 · 09:00", fecha_txt="30 Abr 2027 · 17:00",
         abertura="Valide o problema e a solução com a TIS, antes de investir em escala.",
         publico="Equipas e estudantes com uma ideia ou um protótipo inicial",
         objectivo="A primeira turma de 2027 acompanha equipas que já identificaram um problema e querem perceber se a sua solução faz sentido: falar com utilizadores, construir um protótipo e testá-lo.",
         descricao="Candidaturas de 15 de Março a 30 de Abril de 2027 para a primeira turma de Incubação: gratuita e sem cedência de capital.",
         criterios=["Um problema concreto identificado.", "Equipa disponível para falar com potenciais utilizadores e participar nas sessões."],
         apoio=["Mentoria e engenharia da TIS.", "Entrada gratuita: a TIS não fica com parte da sua empresa."],
         compromissos=["Participar no programa de acompanhamento.", "Partilhar o que aprende ao longo do processo."],
         etapas=[("15 Mar 2027", "Abertura das candidaturas"), ("30 Abr 2027", "Fecho das candidaturas"), ("Maio 2027", "Análise pela equipa")]),
    dict(slug="exemplo-encerrada", nome="Chamada de demonstração: ferramentas para escolas", via="Incubação",
         abre="2026-09-01T09:00:00+01:00", fecha="2026-10-31T17:00:00+01:00",
         abre_txt="1 Set 2026 · 09:00", fecha_txt="31 Out 2026 · 17:00",
         abertura="Exemplo de uma chamada já terminada, para mostrar como a ficha se apresenta depois do prazo.",
         publico="Equipas de estudantes",
         objectivo="Exemplo de uma chamada já terminada, para mostrar como a ficha se comporta depois do prazo.",
         descricao="Exemplo de uma chamada encerrada da Incubadora TIS.",
         criterios=["Equipa ligada a uma instituição de ensino."],
         apoio=["Mentoria."], compromissos=["Participar nas sessões."],
         etapas=[("1 Set 2026", "Abertura"), ("31 Out 2026", "Fecho")]),
]


COM_BANDA = ("incubadora/", "programas/", "oportunidades/", "parcerias/", "impacto/")


def cabecalho(r, activo):
    itens = []
    for url, nome in MENU:
        cur = ' aria-current="page"' if url == activo else ""
        itens.append(f'<a href="{r}{url}"{cur}>{nome}</a>')
    return f'''  <header class="site-header">
    <div class="site-header__bar">
      <a class="brand" href="{r}./" aria-label="Incubadora TIS — início">
        {LOGO}
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menu"><svg class="ico ico--lg" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
      <nav class="nav" id="menu" aria-label="Principal">
        {"".join(itens)}
        <a class="btn btn--blue" href="{r}oportunidades/">Explorar oportunidades {SETA}</a>
      </nav>
    </div>
  </header>'''


def rodape(r, faixa=""):
    return f'''  <footer class="site-footer">{faixa}
    <div class="site-footer__inner">
      <div class="site-footer__top">
        <div class="site-footer__lead">
          <p class="eyebrow eyebrow--light">Contactos</p>
          <h2>Tem uma ideia? Um desafio? Vamos falar.</h2>
          <p>Estamos sempre abertos a conhecer novos projectos, explorar oportunidades e criar ligações que possam dar origem a algo relevante.</p>
          <a class="btn btn--blue" href="{r}contactos/">Falar com a equipa {SETA}</a>
        </div>
        <nav class="site-footer__nav" aria-label="Rodapé">
          <div><h3>Explorar</h3>{"".join(f'<a href="{r}{u}">{n}</a>' for u, n in MENU)}</div>
          <div><h3>Informação</h3><a href="{r}contactos/">Contactos</a><a href="{r}privacidade/">Privacidade</a><!-- endereço do website institucional por confirmar --><a href="#" rel="noopener">Website da TIS ↗</a></div>
        </nav>
      </div>
      <div class="site-footer__bottom">
        <p>© 2026 TIS Digital Ventures · Incubadora TIS</p>
        <p>O nome da unidade é provisório. Conteúdo de exemplo.</p>
      </div>
    </div>
  </footer>'''


# Faixa de fecho: um próximo passo lógico por página (título, botão principal, botão secundário)
BANDAS = {
    "incubadora/": ("Pronto para dar o primeiro passo?", ("programas/", "Conhecer os programas"), ("oportunidades/", "Explorar oportunidades")),
    "programas/": ("Já sabe qual é o seu ponto de partida?", ("oportunidades/", "Explorar oportunidades"), ("contactos/", "Falar com a equipa")),
    "programas/incubacao/": ("A sua ideia pode ser a próxima a ganhar forma.", ("programas/incubacao/#chamadas", "Ver chamadas de Incubação"), ("programas/", "Comparar programas")),
    "programas/fast-track/": ("O seu produto está pronto para o mundo real?", ("programas/fast-track/#chamadas", "Ver chamadas de Fast Track"), ("programas/", "Comparar programas")),
    "oportunidades/": ("Ainda não encontrou a chamada certa?", ("programas/", "Conhecer os programas"), ("contactos/", "Falar com a equipa")),
    "parcerias/": ("Tem um desafio em mente?", ("parcerias/propor/?tipo=desafio", "Propor um desafio"), ("contactos/", "Falar com a equipa")),
    "impacto/": ("O próximo caso pode ser o seu.", ("parcerias/propor/?tipo=desafio", "Propor um desafio"), ("oportunidades/", "Explorar oportunidades")),
}


def banda(r, caminho):
    chave = caminho if caminho in BANDAS else next((k for k in sorted(BANDAS, key=len, reverse=True) if caminho.startswith(k)), "programas/")
    titulo, (u1, t1), (u2, t2) = BANDAS[chave]
    return f'''
    <section class="banda"><div class="banda__in">
      <p class="eyebrow">Vamos avançar?</p>
      <h2>{titulo}</h2>
      <div class="acoes"><a class="btn btn--branco" href="{r}{u1}">{t1} {SETA}</a><a class="btn btn--outline" href="{r}{u2}">{t2}</a></div>
    </div></section>'''


def pagina(caminho, titulo, descricao, corpo, activo="", scripts=(), base=None):
    """caminho: 'programas/' -> programas/index.html; base: prefixo fixo (só na 404)."""
    r = "../" * caminho.count("/") if base is None else base
    extra = "".join(f'\n  <script src="{r}{s}" defer></script>' for s in ("site.js?v=5", *scripts))
    html = f'''<!doctype html>
<html lang="pt-AO">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(titulo)} — Incubadora TIS</title>
  <meta name="description" content="{escape(descricao)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Archivo:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&family=Manrope:wght@300;400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{r}style.css?v=205">
  <link rel="stylesheet" href="{r}paginas.css?v=40">
</head>
<body>
  <a class="skip" href="#conteudo">Saltar para o conteúdo</a>
{cabecalho(r, activo)}
  <main id="conteudo" class="pg-main">
{corpo(r)}
  </main>
{rodape(r, banda(r, caminho) if caminho.startswith(COM_BANDA) and "candidatar/" not in caminho and "propor/" not in caminho else "")}{extra}
</body>
</html>
'''
    destino = RAIZ / (caminho if caminho.endswith(".html") else caminho + "index.html")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8")


def acoes(r, botoes):
    """botoes: [(url, texto), …] — o 1.º é o principal."""
    return '<div class="acoes">' + "".join(
        f'<a class="btn btn--{"outline" if k else "branco"}" href="{u if u.startswith("#") else r + u}">{t}{" " + SETA if k == 0 else ""}</a>'
        for k, (u, t) in enumerate(botoes)) + "</div>"


def topo(r, etiqueta, titulo, lead="", migalhas=(), extra=""):
    nav = ""
    if migalhas:
        lis = "".join(f'<li><a href="{r}{u}">{n}</a></li>' for u, n in migalhas)
        nav = f'<nav class="migalhas" aria-label="Caminho"><ol>{lis}</ol></nav>'
    return f'''    <section class="pg-topo"><div class="pg-topo__in">
      {nav}<p class="eyebrow">{etiqueta}</p>
      <h1>{titulo}</h1>
      {f'<p class="lead">{lead}</p>' if lead else ''}{extra}
    </div></section>'''


def topo_foto(r, img, pos, *a, **k):
    """Topo com a foto do card da página inicial (o card cresce até virar este topo; ver main.js e site.js).
    img vazio: o topo fica com o degradê (como o card de Empresas e parceiros)."""
    # quem chega a partir de um card (main.js deixa a marca "tis-voo") vê o título entrar por cima da foto;
    # o script corre antes da 1.ª pintura, para o texto não piscar
    chegada = ('<script>try{var v=JSON.parse(sessionStorage.getItem("tis-voo")||"null");'
               'if(v&&Date.now()-v.t<5000)document.currentScript.parentNode.classList.add("is-chegada")}catch(e){}</script>')
    html = topo(r, *a, **k).replace('<div class="pg-topo__in">', chegada + '<div class="pg-topo__in">', 1)
    if not img:
        return html.replace('<section class="pg-topo">', '<section class="pg-topo" data-voo>', 1)
    return html.replace('<section class="pg-topo">',
        f'<section class="pg-topo pg-topo--foto" data-voo style="--foto:url({r}assets/card-figma/{img});--foto-pos:{pos}">', 1)


def sec(conteudo, tom="", id=""):
    i = f' id="{id}"' if id else ""
    return f'\n    <section{i} class="pg-sec{" pg-sec--" + tom if tom else ""}"><div class="pg-sec__in">{conteudo}</div></section>'


def cab(etiqueta, titulo, intro=""):
    return f'<p class="eyebrow">{etiqueta}</p><h2>{titulo}</h2>' + (f'<p class="pg-sec__intro">{intro}</p>' if intro else "")


def cartoes(itens):
    return '<div class="grelha">' + "".join(
        f'<article class="cartao">{f"<span class=cartao__n>{n}</span>" if n else ""}<h3>{t}</h3><p>{p}</p>{link}</article>'
        for n, t, p, link in itens) + "</div>"


def seta(url, texto):
    return f'<a class="seta" href="{url}">{texto} →</a>'


def lista(itens):
    return '<ul class="lista">' + "".join(f"<li><strong>{a}</strong><span>{b}</span></li>" for a, b in itens) + "</ul>"


def passos(itens):
    """Passos numerados: [(título, texto), …]"""
    return '<ol class="passos-n">' + "".join(f'<li><span class="passos-n__n">{n:02d}</span><h3>{t}</h3><p>{p}</p></li>'
                                              for n, (t, p) in enumerate(itens, 1)) + "</ol>"


def verificar(itens):
    return '<ul class="verificar">' + "".join(f"<li>{x}</li>" for x in itens) + "</ul>"


def faz_nao(titulo_a, a, titulo_b, b):
    col = lambda t, xs, cls: f'<div class="faz__col faz__col--{cls}"><h3>{t}</h3><ul>' + "".join(f"<li>{x}</li>" for x in xs) + "</ul></div>"
    return '<div class="faz">' + col(titulo_a, a, "sim") + col(titulo_b, b, "nao") + "</div>"


def faq(itens):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in itens) + "</div>"


def nesta_pagina(itens):
    return ('<nav class="nesta" aria-label="Nesta página"><span class="nesta__t">Nesta página</span>'
            + "".join(f'<a href="#{i}">{t}</a>' for i, t in itens) + "</nav>")


def proximo(r, startup, organizacao, parceiro):
    """Bloco "Para onde quer ir a seguir?": um caminho por perfil (url, texto)."""
    perfis = [("Tenho uma ideia ou startup", startup), ("Represento uma organização", organizacao), ("Quero ser parceiro", parceiro)]
    return sec(cab("O seu próximo passo", "Para onde quer ir a seguir?", "Escolha o caminho que corresponde a si.")
               + '<div class="perfis">' + "".join(
                   f'<a class="perfil" href="{r}{u}"><span class="perfil__quem">{q}</span><span class="perfil__o">{t}</span>{SETA}</a>'
                   for q, (u, t) in perfis) + "</div>", "claro")


def datas(c):
    return f'data-chamada="{c["slug"]}" data-abre="{c["abre"]}" data-fecha="{c["fecha"]}"'


def cartao_chamada(r, c):
    return f'''<article class="cartao chamada" {datas(c)}>
      <div class="chamada__topo"><span class="estado" data-estado-texto></span><span class="nota">Conteúdo fictício</span></div>
      <h3>{c["nome"]}</h3>
      <dl class="chamada__meta"><div><dt>Destinatários</dt><dd>{c["publico"]}</dd></div>
      <div><dt><span data-quando="aberta">Candidaturas até</span><span data-quando="anunciada" hidden>Abre a {c["abre_txt"]} · fecha a</span><span data-quando="encerrada" hidden>Encerrou a</span></dt><dd>{c["fecha_txt"]}</dd></div><div><dt>Programa</dt><dd>{c["via"]}</dd></div></dl>
      {seta(f'{r}oportunidades/{c["slug"]}/', "Ver chamada")}
    </article>'''


def lista_chamadas(r, via=None):
    cs = [c for c in CHAMADAS if via is None or c["via"] == via]
    return '<div class="grelha" data-ordenar>' + "".join(cartao_chamada(r, c) for c in cs) + "</div>"


# ---------- As cinco etapas do percurso (os "Explorar o percurso" da página inicial chegam aqui) ----------
# id, nome, título, entra, sai, texto, próximos passos (endereço, texto)
FASES = [
    ("descoberta", "Descoberta", "Tudo começa pelo problema.", "Uma ideia", "Um problema bem definido",
     "Compreender o problema, identificar oportunidades e perceber para quem estamos a criar. Uma ideia solta ganha contornos e fica claro o que vale a pena testar primeiro.",
     [("programas/incubacao/", "Explorar Incubação"), ("oportunidades/", "Explorar oportunidades")]),
    ("incubacao", "Incubação", "Dar forma à solução, com a TIS ao lado.", "Um problema definido", "Um protótipo",
     "É hora de explorar ideias, estruturar a solução e construir o primeiro produto, com mentoria e engenharia da TIS. A entrada é gratuita e sem cedência de capital.",
     [("programas/incubacao/", "Explorar Incubação"), ("programas/incubacao/#chamadas", "Ver chamadas de Incubação")]),
    ("validacao", "Validação", "Pôr a solução à prova.", "Um protótipo", "Uma solução validada",
     "A solução é testada numa prova de conceito (piloto) com uma organização real, com objectivo, prazo e forma de medir o resultado. Recolhemos feedback e percebemos o que realmente funciona.",
     [("programas/fast-track/", "Explorar Fast Track"), ("parcerias/propor/?tipo=desafio", "Propor um desafio")]),
    ("aceleracao", "Aceleração", "Preparar para o mercado.", "Uma solução validada", "Um produto pronto a operar",
     "Com o que o piloto ensinou, o produto é afinado e preparado para a operação. Já tem um produto que funciona e um desafio de cliente? Pode entrar directamente pelo Fast Track.",
     [("programas/fast-track/", "Explorar Fast Track"), ("programas/", "Comparar programas")]),
    ("escala", "Escala", "De um cliente para muitos.", "Um produto pronto a operar", "Vários clientes",
     "O próximo desafio é crescer, chegar a mais organizações e multiplicar o valor da solução. Cada avanço é medido e publicado com data e fonte.",
     [("impacto/", "Conhecer o modelo de impacto"), ("parcerias/", "Explorar parcerias")]),
]


def percurso(r):
    indice = lista([(f'<a class="ligacao-fase" href="#{i}">{n:02d} · {nome}</a>', frase) for n, (i, nome, frase, *_) in enumerate(FASES, 1)])
    saida = sec(cab("O percurso", "Da primeira ideia à próxima possibilidade.",
                    "Cada projecto tem o seu ritmo. Não precisa de começar do zero: entra na etapa em que a sua solução está e avança a partir daí.")
                + indice, "claro", "percurso")
    for n, (i, nome, frase, entra, sai, texto, ps) in enumerate(FASES, 1):
        botoes = "".join(f'<a class="btn btn--{"blue" if k == 0 else "linha"}" href="{r}{u}">{t}{" " + SETA if k == 0 else ""}</a>' for k, (u, t) in enumerate(ps))
        saida += sec(cab(f"Etapa {n:02d} · {nome}", frase, texto) + lista([("Entra", entra), ("Sai", sai)]) + f'<div class="acoes">{botoes}</div>',
                     "claro" if n % 2 == 0 else "", i)
    return saida


# ================= A Incubadora =================
pagina("incubadora/", "A Incubadora", "Conheça a Incubadora TIS: missão, apoios da TIS, as cinco etapas do percurso e respostas às perguntas mais comuns.", lambda r:
    topo_foto(r, "incubadora.jpg", "50% 50%", "A Incubadora", "Onde boas ideias encontram o caminho para funcionar.",
         "A Incubadora TIS junta empreendedores, equipas e organizações para transformar desafios reais em soluções digitais, com mentoria, engenharia da TIS e ligação ao mercado.",
         extra=acoes(r, [("programas/", "Conhecer os programas"), ("#percurso", "Explorar o percurso")]))
    + sec(nesta_pagina([("missao", "Missão"), ("para-quem", "Para quem é"), ("actuacao", "O que a TIS traz"), ("percurso", "O percurso"), ("perguntas", "Perguntas frequentes")]), "fino")
    + sec('<p class="aviso">Texto de trabalho. A missão, os valores e o nome da unidade aguardam validação institucional.</p>'
          '<div class="dupla"><div><p class="eyebrow">A nossa missão</p><h2>Ajudar boas soluções a provar que funcionam, antes de crescer.</h2></div>'
          '<p class="dupla__texto">Acreditamos que uma ideia ganha força quando é testada com quem tem o problema. Por isso, acompanhamos cada equipa desde a compreensão do desafio até à validação com organizações reais.</p></div>'
          + cartoes([("", "Rigor", "Só chamamos resultado ao que foi medido, com data e fonte.", ""),
                     ("", "Proximidade", "Trabalhamos perto das equipas, das organizações e dos problemas que querem resolver.", ""),
                     ("", "Transparência", "Cada chamada tem critérios públicos, e cada decisão é explicada.", "")]), id="missao")
    + sec(cab("Para quem é", "Um espaço para quem cria, para quem tem desafios e para quem quer contribuir.")
          + cartoes([("01", "Startups e equipas", "Tem uma ideia, um protótipo ou um produto em desenvolvimento? A Incubadora ajuda a validar o problema, construir a solução e testá-la com quem a vai usar.", seta(f"{r}programas/", "Conhecer os programas")),
                     ("02", "Empresas e organismos públicos", "Tem um problema que a tecnologia pode resolver? Traga-o: procuramos a equipa certa e organizamos uma prova de conceito (piloto).", seta(f"{r}parcerias/propor/?tipo=desafio", "Propor um desafio")),
                     ("03", "Universidades e parceiros", "Quer contribuir com talento, mentoria, espaço ou recursos? Há várias formas de fazer parte da rede.", seta(f"{r}parcerias/", "Explorar parcerias"))]), "claro", "para-quem")
    + sec(cab("Para onde queremos ir", "Três prioridades que orientam o nosso trabalho.")
          + cartoes([("01", "Organizações mais digitais", "Ajudar empresas e instituições angolanas a ganhar capacidade digital e a resolver problemas com tecnologia.", ""),
                     ("02", "Talento que cria soluções", "Desenvolver competências em estudantes, equipas e comunidades, através de projectos com utilidade real.", ""),
                     ("03", "Soluções que se sustentam", "Criar condições para que as soluções validadas continuem a crescer depois da Incubadora.", "")]))
    + sec(cab('O que a <span class="sigla">TIS</span> traz', "Três apoios, ao longo de todo o percurso.")
          + cartoes([("01", "Mentoria", "Acompanhamento para compreender o problema, definir prioridades e testar hipóteses com método.", seta(f"{r}programas/incubacao/", "Explorar Incubação")),
                     ("02", "Engenharia TIS", "Apoio técnico para construir, melhorar e preparar o produto para ser usado.", seta(f"{r}programas/", "Conhecer os programas")),
                     ("03", "Ligação ao mercado", "Aproximação a organizações dispostas a testar uma solução numa prova de conceito (piloto).", seta(f"{r}programas/fast-track/", "Explorar Fast Track"))]), "claro", "actuacao")
    + sec(cab("Como trabalhamos", "Quatro princípios que guiam cada projecto.")
          + passos([("Começar pelo problema", "Antes de escrever código, confirmamos que o problema existe e quem o sente."),
                    ("Testar cedo", "Uma solução pequena posta à prova ensina mais do que um plano grande no papel."),
                    ("Trabalhar com quem tem o problema", "As organizações participam desde o início, não só no fim."),
                    ("Medir antes de afirmar", "Só chamamos resultado ao que foi medido, com data e fonte.")]))
    + percurso(r)
    + sec(cab("Expectativas claras", "O que a Incubadora faz, e o que não faz.")
          # A CONFIRMAR: investimento ou financiamento directo (se não existir, acrescentar aqui "Não investimos capital")
          + faz_nao("Fazemos", ["Acompanhamos a sua equipa com mentoria e engenharia.", "Aproximamo-lo de organizações com desafios reais.", "Explicamos os critérios e as decisões."],
                    "Não fazemos", ["Não ficamos com parte da sua empresa na Incubação.", "Não garantimos um cliente nem um contrato no fim do piloto.", "Não recebemos candidaturas fora das chamadas."]))
    + sec(cab("Quem somos", "Uma iniciativa da TIS Digital Ventures.",
              "A Incubadora TIS é uma unidade da TIS Digital Ventures. Junta a experiência de engenharia da TIS a uma rede de organizações e parceiros, para ajudar novas soluções digitais a nascer em Angola."), "claro")
    + sec(cab("Perguntas frequentes", "O que nos costumam perguntar.")
          + faq([("Preciso de ter uma empresa constituída?", f'Não necessariamente. As condições de cada chamada estão na respectiva ficha. Consulte-as em {seta(r + "oportunidades/", "Oportunidades")}'),
                 ("Quanto custa participar?", "A Incubação é gratuita e a TIS não fica com parte da sua empresa. As condições finais estão sujeitas a validação institucional."),
                 ("Posso candidatar-me a qualquer momento?", f'As candidaturas são recebidas durante as chamadas abertas. Veja as chamadas abertas e anunciadas em {seta(r + "oportunidades/", "Oportunidades")}'),
                 ("Posso participar se estiver fora de Angola?", "Depende de cada chamada. Os critérios estão na ficha, e o formulário tem a opção “Fora de Angola”."),
                 ("Que programa é o certo para mim?", f'Se ainda tem uma ideia ou um protótipo, comece pela Incubação. Se já tem um produto que alguém pode experimentar, veja o Fast Track. {seta(r + "programas/#escolher", "Comparar programas")}'),
                 ("Que tipo de projectos procuram?", "Soluções digitais que respondam a problemas reais de organizações e comunidades em Angola. Cada chamada indica o sector e o desafio."),
                 # A CONFIRMAR: duração típica do acompanhamento
                 ("Quanto tempo dura o acompanhamento?", "Depende do programa e da chamada. O calendário de cada chamada está na sua ficha."),
                 ("Preciso de ter uma equipa técnica?", "Na Incubação, não necessariamente: a engenharia da TIS apoia a construção. No Fast Track, o produto já tem de funcionar."),
                 ("Sou uma empresa. Posso trazer um problema sem ter uma startup?", f'Sim. Analisamos o pedido e dizemos-lhe se é possível organizar um piloto. {seta(r + "parcerias/propor/?tipo=desafio", "Propor um desafio")}')]), id="perguntas")
    + proximo(r, ("programas/#escolher", "Ver que programa é para mim"), ("parcerias/propor/?tipo=desafio", "Propor um desafio"), ("parcerias/#formas", "Ver as formas de colaborar")),
    activo="incubadora/")


# ================= Programas =================
def comparacao(r):
    linhas = [
        ("01", "Incubação", "Uma ideia. Muitas possibilidades.", "Ideia ou protótipo inicial",
         ["Mentoria e engenharia TIS", "Entrada gratuita", "Sem cedência de capital"], "programas/incubacao/", "Explorar Incubação"),
        ("02", "Fast Track", "Do teste para o mundo real.", "Produto demonstrável e um desafio de cliente",
         ["Ligação a uma organização", "Prova de conceito (piloto)", "Acompanhamento da TIS"], "programas/fast-track/", "Explorar Fast Track"),
        ("03", "Studio", "Criar em conjunto.", "Por convite ou selecção",
         ["Equipa e engenharia partilhadas", "Condições definidas para cada projecto"], "programas/#studio", "Conhecer o Studio"),
    ]
    corpo = "".join(
        f'<li class="modal"><span class="modal__n">{n}</span><div class="modal__nome"><h3>{nome}</h3><p>{desc}</p></div>'
        f'<p class="modal__entrada">{entrada}</p><ul class="modal__apoio">{"".join(f"<li>{x}</li>" for x in apoio)}</ul>'
        f'<div>{seta(r + url, accao_txt)}</div></li>' for n, nome, desc, entrada, apoio, url, accao_txt in linhas)
    return ('<div class="modais"><div class="modais__cab" aria-hidden="true"><span></span><span>Programa</span><span>Para quem</span>'
            f'<span>O que recebe</span><span>Próximo passo</span></div><ol>{corpo}</ol></div>')


pagina("programas/", "Programas", "Incubação, Fast Track e Studio: compare a fase de entrada, o apoio e as condições de cada programa da Incubadora TIS.", lambda r:
    topo_foto(r, "programas.jpg?v=2", "50% 100%", "Programas", "Cada projecto tem o seu ponto de partida.",
              "Incubação, Fast Track e Studio são três formas de desenvolver a sua solução com a TIS. Compare a fase de entrada, o apoio e as condições, e escolha a que corresponde ao momento do seu projecto.",
              extra=acoes(r, [("oportunidades/", "Explorar oportunidades"), ("#escolher", "Qual programa é para mim?")]))
    + sec(cab("Comparar", "Três programas, lado a lado.") + comparacao(r))
    + sec(cab("Em dúvida?", "Três perguntas para encontrar o seu programa.")
          + lista([("Ainda está a definir a ideia ou tem um protótipo inicial?", seta(f"{r}programas/incubacao/", "Incubação")),
                   ("Já tem um produto que alguém pode experimentar?", seta(f"{r}programas/fast-track/", "Fast Track")),
                   ("Foi convidado pela TIS ou quer criar um produto em conjunto?", seta("#studio", "Studio"))])
          + f'<p class="nota">Ainda não tem a certeza? Ajudamos a decidir. {seta(r + "contactos/", "Falar com a equipa")}</p>', "claro", "escolher")
    + sec(cab("Em todos os programas", "O mesmo método, em momentos diferentes.",
              "Seja qual for o ponto de partida, todos os programas seguem o mesmo percurso: compreender o problema, construir com intenção e testar com quem tem o desafio. O que muda é a etapa em que entra e o tipo de apoio de que precisa.")
          + lista([("Incubação", "Etapas 01 e 02 — Descoberta e Incubação"), ("Fast Track", "Etapas 03 e 04 — Validação e Aceleração"), ("Studio", "Transversal: acompanha o produto em todas as etapas")])
          + f'<div class="acoes"><a class="btn btn--linha" href="{r}incubadora/#percurso">Explorar o percurso</a></div>')
    + sec(cab("E depois?", "O fim de um programa pode ser o início do próximo.")
          + passos([("Depois da Incubação", "Com um protótipo validado, a equipa pode candidatar-se ao Fast Track e testar o produto com uma organização."),
                    ("Depois do Fast Track", "Com o piloto concluído, o resultado é registado e a solução prepara-se para crescer."),
                    ("Em qualquer momento", "A rede de parceiros continua disponível para novas ligações.")]), "claro")
    + sec(cab("Studio", "Criar em conjunto pode abrir novos caminhos.",
              "O Studio é uma modalidade de co-criação em que a TIS e os seus parceiros unem conhecimento e capacidade técnica para desenvolver novos produtos digitais. Não tem candidaturas abertas ao público: a participação é por convite ou selecção.")
          + lista([("Entrada", "Por convite ou selecção."), ("Apoio", "Equipa e engenharia partilhadas."), ("Condições", "Definidas para cada projecto.")])
          + f'<div class="acoes"><a class="btn btn--blue" href="{r}contactos/">Falar com a equipa {SETA}</a></div>'
          + f'<p class="nota">Tem uma organização e uma ideia de produto para desenvolver com a TIS? {seta(r + "parcerias/", "Explorar parcerias")}</p>', id="studio")
    + sec(cab("Perguntas frequentes", "Sobre os programas.")
          + faq([("Posso mudar de programa?", "Sim. Os programas são etapas de um mesmo percurso: quem conclui a Incubação pode candidatar-se ao Fast Track."),
                 # A CONFIRMAR: candidatura simultânea a mais de um programa
                 ("Posso candidatar-me a mais de um programa ao mesmo tempo?", "Cada chamada indica as suas regras de participação. Em caso de dúvida, fale com a equipa antes de se candidatar."),
                 # A CONFIRMAR: condições financeiras do Fast Track e do Studio
                 ("Os programas são pagos?", "A Incubação é gratuita e sem cedência de capital. As condições do Fast Track e do Studio constam de cada chamada ou acordo.")]), "claro")
    + proximo(r, ("oportunidades/", "Ver chamadas abertas"), ("parcerias/propor/?tipo=desafio", "Propor um desafio que dê origem a uma chamada"), ("programas/#studio", "Conhecer o Studio e as parcerias")),
    activo="programas/")


def programa(slug, nome, h1, lead, factos, para_h2, para_txt, recebe, nota_fase, exemplo, faz, sai, condicoes, como, chamadas_h2,
             sem_abertas, extra_seccoes, perguntas, prox, descricao):
    pagina(f"programas/{slug}/", nome, descricao, lambda r:
        topo(r, f"Programa · {nome}", h1, lead, migalhas=[("programas/", "← Programas")],
             extra='<p class="destaques">' + "".join(f"<span>{f}</span>" for f in factos) + "</p>"
             + acoes(r, [("#chamadas", f"Ver chamadas de {nome}"), ("programas/", "Comparar programas")]))
        + sec(cab("Para quem é", para_h2, para_txt) + '<h3 class="sub">O que recebe</h3>' + lista(recebe)
              + f'<p class="nota">{nota_fase} {seta(r + "incubadora/#percurso", "Explorar o percurso")}</p>')
        + extra_seccoes(r)
        + (sec(cab("Um exemplo", exemplo[0]) + f'<p class="aviso">Exemplo ilustrativo.</p><p class="pg-sec__intro">{exemplo[1]}</p>', "claro") if exemplo else "")
        + sec(cab("Da sua parte", "O que esperamos da sua equipa.") + verificar(faz) + f'<h3 class="sub">{sai[0]}</h3>' + verificar(sai[1]))
        + sec(cab("Antes de se candidatar", "O que precisa de saber.") + lista(condicoes), "claro")
        + sec(cab("Como decorre", como[0]) + passos(como[1]))
        + sec(cab("Oportunidades", chamadas_h2, f"Veja as chamadas abertas, anunciadas e encerradas da {nome}." if nome == "Incubação" else f"Veja as chamadas abertas, anunciadas e encerradas do {nome}.")
              + lista_chamadas(r, nome)
              + f'<p class="aviso" data-sem-abertas hidden>{sem_abertas} {seta(r + "oportunidades/", "Explorar oportunidades")}</p>', "claro", "chamadas")
        + sec(cab("Perguntas frequentes", f"Sobre a {nome}." if nome == "Incubação" else f"Sobre o {nome}.") + faq(perguntas(r)))
        + proximo(r, *prox),
        activo="programas/")


programa("incubacao", "Incubação", "Uma ideia. Muitas possibilidades.",
         "Tem uma ideia ou um protótipo inicial? Na Incubação trabalhamos consigo para compreender o problema, desenvolver a solução e perceber se existe uma oportunidade real, antes de investir em escala.",
         ["Entrada gratuita", "Sem cedência de capital", "Mentoria e engenharia TIS"],
         "Para equipas que querem transformar uma ideia numa solução.",
         "Estudantes, equipas e startups em fase inicial que já identificaram um problema e querem perceber se a sua solução faz sentido.",
         [("Mentoria", "Sessões para definir o problema, conhecer o público e escolher as hipóteses a testar primeiro."),
          ("Engenharia TIS", "Apoio técnico para construir o primeiro protótipo."),
          ("Método", "Um percurso claro, da Descoberta à Validação, com objectivos em cada etapa.")],
         "No percurso, a Incubação cobre as etapas 01 (Descoberta) e 02 (Incubação): entra um problema definido e sai um protótipo.",
         ("De uma ideia a um protótipo testado.",
          "Uma equipa de estudantes de Benguela quer ajudar pequenos agricultores a vender melhor. Na Descoberta, falam com 20 agricultores e percebem que o problema não é vender: é saber o preço justo. Na Incubação, constroem com a engenharia da TIS um protótipo simples de consulta de preços por SMS e testam-no com 10 agricultores."),
         ["Falar com potenciais utilizadores, desde a primeira semana.", "Participar nas sessões de mentoria e de acompanhamento.",
          "Construir e testar versões pequenas da solução.", "Partilhar o que aprende: o que funcionou e o que não funcionou."],
         ("No fim da Incubação, sai com:", ["Um problema confirmado com utilizadores reais.", "Um protótipo testado.", "Um plano claro para o próximo passo, que pode ser o Fast Track."]),
         [("Custo", "A entrada é gratuita e a TIS não fica com parte da sua empresa. As condições estão sujeitas a validação institucional."),
          ("Equipa", "Disponibilidade para falar com potenciais utilizadores e para participar nas sessões de mentoria."),
          ("Problema", "Um problema concreto, mesmo que a solução ainda esteja em aberto.")],
         ("Da candidatura ao protótipo, em três passos.",
          [("Candidatura", "Em três passos, sem criar conta, durante uma chamada aberta. Demora cerca de 10 minutos."),
           ("Análise", "A equipa da Incubadora avalia as candidaturas segundo os critérios publicados na chamada."),
           ("Incubação", "Começa o trabalho: validar o problema, desenhar a solução e construir o protótipo.")]),
         "Chamadas para a Incubação.",
         "De momento não há chamadas abertas para a Incubação. A próxima é anunciada em Oportunidades; entretanto, pode preparar a candidatura com a lista de informação de cada ficha.",
         lambda r: "",
         lambda r: [("Preciso de saber programar?", "Não. A engenharia da TIS apoia a construção do protótipo."),
                    # A CONFIRMAR: candidaturas individuais e duração da turma
                    ("Posso candidatar-me sozinho?", "Os requisitos de equipa estão nos critérios de cada chamada. Recomendamos que tenha pelo menos mais uma pessoa consigo."),
                    ("Quanto tempo demora?", "O calendário de cada turma está na ficha da chamada."),
                    ("E se a minha ideia mudar durante a Incubação?", "É normal, e é um bom sinal. Muitas vezes a Descoberta mostra que o problema certo é outro.")],
         [("programas/incubacao/#chamadas", "Ver chamadas de Incubação"), ("parcerias/propor/?tipo=desafio", "Propor um desafio para equipas incubadas"), ("parcerias/#onpremises", "Acolher equipas no seu espaço")],
         "Tem uma ideia ou um protótipo? A Incubação da TIS é gratuita, sem cedência de capital, com mentoria e engenharia para validar a sua solução.")


def fast_track_extra(r):
    return (sec(cab("Explicado de forma simples", "O que é um piloto?",
                    "É um teste combinado entre a sua equipa e uma organização: durante um período definido, o seu produto é usado num contexto real, com um objectivo e uma forma de medir acordados antes de começar. No fim, ambos sabem se a solução resolve o problema.")
                # A CONFIRMAR: duração típica de um piloto
                + cartoes([("", "Objectivo claro", "Ex.: reduzir o tempo de registo de vendas.", ""),
                           ("", "Prazo definido", "Acordado com a organização antes de começar.", ""),
                           ("", "Medida acordada", "O que conta como sucesso, escrito antes de começar.", "")]), "claro")
            + sec(cab("Exemplos de desafios", "Que tipo de desafios aparecem no Fast Track?")
                  + '<p class="aviso">Exemplos ilustrativos.</p>'
                  + verificar(["Uma rede de lojas que perde vendas por falta de stock.", "Uma PME que demora semanas a cobrar facturas.", "Uma instituição que gere inscrições em papel."]))
            + sec(cab("Depois do piloto", "O que acontece quando o piloto termina.",
                      # A CONFIRMAR: papel da TIS num eventual acordo comercial
                      "O resultado é registado com data e fonte. Se a solução funcionou, a equipa e a organização decidem os próximos passos, que podem passar por um acordo entre ambas. Se não funcionou, a equipa fica com dados reais para melhorar o produto."), "claro"))


programa("fast-track", "Fast Track", "O seu produto está pronto para sair do ambiente de teste?",
         "Se já tem um produto demonstrável, o Fast Track aproxima a sua equipa de uma organização com um desafio concreto, através de uma prova de conceito (piloto) com objectivo e forma de medir.",
         ["Produto demonstrável", "Organização real", "Piloto acompanhado pela TIS"],
         "Para equipas que já têm algo para mostrar.",
         "Startups e equipas com um produto que já funciona e que querem testá-lo com quem tem o problema.",
         [("Ligação a uma organização", "Aproximação a uma empresa ou instituição com o desafio que o seu produto resolve."),
          ("Prova de conceito (piloto)", "Um teste combinado com a organização, com objectivo, prazo e forma de medir o resultado."),
          ("Acompanhamento da TIS", "Mentoria e engenharia durante o piloto.")],
         "No percurso, o Fast Track corresponde às etapas 03 (Validação) e 04 (Aceleração).",
         None,
         ["Mostrar o produto a funcionar, antes e durante o piloto.", "Acordar com a organização o objectivo e a forma de medir.",
          "Participar nas sessões de acompanhamento.", "Partilhar os resultados do teste, com data e fonte."],
         ("No fim do Fast Track, sai com:", ["O resultado de um teste real, medido e registado.", "A opinião de uma organização que usou o produto.", "Dados para decidir o próximo passo: crescer ou melhorar."]),
         [("Produto", "Já funciona e pode ser mostrado: uma ligação, um vídeo ou uma demonstração presencial."),
          ("Desafio", "Um problema de cliente a que o seu produto responda."),
          ("Disponibilidade", "Tempo para acordar e acompanhar o piloto com a organização.")],
         ("Do produto ao piloto, em três passos.",
          [("Candidatura", "Em três passos, com a evidência do produto. Sem criar conta."),
           ("Análise", "A equipa avalia se o produto responde ao desafio da organização."),
           ("Piloto", "Teste em contexto real, com objectivo e forma de medir. O resultado é registado com data e fonte.")]),
         "Chamadas para o Fast Track.",
         "De momento não há chamadas abertas para o Fast Track. Acompanhe as próximas em Oportunidades.",
         fast_track_extra,
         lambda r: [("Tenho de encontrar o cliente?", "Não. A TIS aproxima a sua equipa de uma organização com o desafio da chamada."),
                    # A CONFIRMAR: quem paga o piloto e propriedade do produto
                    ("O piloto é pago pela organização?", "As condições de cada piloto são acordadas entre as partes e descritas na chamada."),
                    ("Quem fica com a propriedade do produto?", "A propriedade do produto é tratada nos termos de cada chamada. Leia-os antes de se candidatar."),
                    ("Sou uma organização com um desafio. Como entro?", f'Pelo lado das empresas: {seta(r + "parcerias/propor/?tipo=desafio", "Propor um desafio")}')],
         [("programas/fast-track/#chamadas", "Ver chamadas de Fast Track"), ("parcerias/propor/?tipo=desafio", "Propor um desafio para um piloto"), ("parcerias/propor/?tipo=institucional", "Propor uma parceria institucional")],
         "Tem um produto que já funciona? O Fast Track liga a sua equipa a uma organização real para uma prova de conceito acompanhada pela TIS.")


# ================= Oportunidades =================
pagina("oportunidades/", "Oportunidades", "Chamadas abertas, anunciadas e encerradas da Incubadora TIS, com destinatários, critérios e prazos. Candidatura sem criar conta.", lambda r:
    topo_foto(r, "oportunidades.jpg", "50% 0%", "Oportunidades", "Encontre a chamada certa para o seu projecto.",
              "Aqui estão as chamadas da Incubadora TIS: abertas, anunciadas e encerradas. Abra uma chamada para ver a quem se dirige, os critérios e o prazo. A candidatura demora cerca de 10 minutos e não precisa de criar conta.",
              extra=acoes(r, [("#chamadas", "Ver as chamadas"), ("programas/", "Conhecer os programas")]))
    + sec(cab("Como funciona", "Da chamada à candidatura, em três passos.")
          + passos([("Escolha uma chamada", "Veja o estado, os destinatários e o prazo."),
                    ("Leia os critérios", "Na ficha estão o desafio, o apoio e a informação a preparar."),
                    ("Candidate-se", "Em três passos, sem criar conta, até ao fecho.")]))
    + sec('<p class="aviso">Chamadas fictícias, para demonstrar o protótipo. Os prazos estão em hora de Angola.</p>'
          f'<p class="aviso" data-sem-abertas hidden><strong>A próxima oportunidade pode começar consigo.</strong> Estamos a preparar novas chamadas. Enquanto isso, conheça os programas e veja o que precisa de preparar. {seta(r + "programas/", "Conhecer os programas")}</p>'
          '<div class="filtro"><h2 class="filtro__titulo">Mostrar</h2><div class="filtro__opcoes" role="group" aria-label="Filtrar por estado">'
          + "".join(f'<button type="button" class="pilula" data-filtro="{v}" aria-pressed="{"true" if not v else "false"}">{t}</button>'
                    for v, t in [("", "Todas"), ("aberta", "Abertas"), ("anunciada", "Anunciadas"), ("encerrada", "Encerradas")])
          + '</div></div>'
          + '<p class="legenda"><span><b>Aberta</b> aceita candidaturas</span><span><b>Anunciada</b> data de abertura definida</span><span><b>Encerrada</b> já não aceita candidaturas</span></p>'
          + lista_chamadas(r) + '<p class="nota" data-filtro-vazio hidden role="status">Não há chamadas neste estado.</p>', "claro", "chamadas")
    + sec(cab("Antes de se candidatar", "Está pronto para se candidatar?")
          + verificar(["Li os critérios da chamada e a minha equipa cumpre-os.", "Sei explicar o problema e para quem é a solução.",
                       "Tenho uma forma de mostrar o produto (obrigatório no Fast Track).", "Tenho cerca de 10 minutos para preencher o formulário."]))
    + sec(cab("O que avaliamos", "O que olhamos numa candidatura.")
          + lista([("Clareza do problema", "Sabemos quem o sente e porque importa?"), ("Adequação à chamada", "A solução responde ao desafio publicado?"),
                   ("Equipa", "Tem disponibilidade e compromisso para o programa?"), ("Fase do produto", "Corresponde ao programa da chamada?")])
          + '<p class="nota">Os critérios específicos de cada chamada prevalecem e estão na sua ficha.</p>', "claro")
    + sec(cab("Perguntas frequentes", "Sobre as chamadas.")
          + faq([  # A CONFIRMAR: resposta a todas as candidaturas e candidaturas múltiplas
                 ("Recebo resposta mesmo que não seja seleccionado?", "A análise segue o calendário publicado em cada chamada, e as datas estão na ficha."),
                 ("Posso candidatar-me a várias chamadas?", "Cada chamada indica as suas regras de participação. Em caso de dúvida, fale com a equipa."),
                 ("Quando abre a próxima chamada?", "As chamadas anunciadas aparecem nesta página com a data de abertura."),
                 ("Não sei qual programa é para mim.", f'Responda a três perguntas em {seta(r + "programas/#escolher", "Qual programa é para mim?")}')]))
    + sec(cab("Para organizações", "Tem um desafio que pode dar origem a uma chamada?",
              "As chamadas nascem de problemas reais. Se a sua organização tem um desafio, partilhe-o connosco.")
          + f'<div class="acoes"><a class="btn btn--blue" href="{r}parcerias/propor/?tipo=desafio">Propor um desafio {SETA}</a></div>', "claro")
    + proximo(r, ("programas/#escolher", "Comparar programas"), ("parcerias/propor/?tipo=desafio", "Propor um desafio"), ("parcerias/", "Explorar parcerias")),
    activo="oportunidades/")


def accao(r, c):
    base = f'{r}oportunidades/'
    prog = f'{r}programas/{"fast-track" if c["via"] == "Fast Track" else "incubacao"}/'
    return (f'<div data-quando="aberta" hidden><a class="btn btn--blue" href="{base}{c["slug"]}/candidatar/">Candidatar-me {SETA}</a><p class="nota">Demora cerca de 10 minutos.</p></div>'
            f'<div data-quando="anunciada" hidden><p class="nota">As candidaturas abrem a {c["abre_txt"]}. Prepare já a informação necessária.</p><a class="btn btn--linha" href="{base}">Ver outras oportunidades</a></div>'
            f'<div data-quando="encerrada" hidden><p class="nota">Esta chamada terminou a {c["fecha_txt"]}.</p><a class="btn btn--linha" href="{base}">Ver chamadas abertas</a> {seta(prog, "Conhecer a " + c["via"] if c["via"] == "Incubação" else "Conhecer o " + c["via"])}</div>')


def ul(xs, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{x}</li>" for x in xs) + f"</{tag}>"


for c in CHAMADAS:
    via_slug = "fast-track" if c["via"] == "Fast Track" else "incubacao"
    pagina(f'oportunidades/{c["slug"]}/', c["nome"], c["descricao"], lambda r, c=c, v=via_slug:
        f'<div {datas(c)}>'
        + topo(r, f'Chamada · {c["via"]}', c["nome"], c["abertura"], migalhas=[("oportunidades/", "← Oportunidades")],
               extra=f'<span class="estado" data-estado-texto></span><dl class="factos"><div><dt>Abre a</dt><dd>{c["abre_txt"]}</dd></div><div><dt>Candidaturas até</dt><dd>{c["fecha_txt"]} (hora de Angola)</dd></div></dl>')
        + sec(f'''<p class="aviso">Ficha fictícia, preparada para o protótipo.</p>
      <div class="ficha"><div class="ficha__corpo">
        <section><h2>Para quem é</h2><p>{c["publico"]}. {seta(f"{r}programas/{v}/", "Saber mais sobre " + ("a " if c["via"] == "Incubação" else "o ") + c["via"])}</p></section>
        <section><h2>O desafio</h2><p>{c["objectivo"]}</p></section>
        <section><h2>Critérios de participação</h2>{ul(c["criterios"])}<div class="so-movel">{accao(r, c)}</div></section>
        <section><h2>O que recebe e o que se compromete a fazer</h2><h3>O que recebe</h3>{ul(c["apoio"])}<h3>O seu compromisso</h3>{ul(c["compromissos"])}</section>
        <section><h2>Calendário</h2>{lista(c["etapas"])}</section>
        <section><h2>Prepare antes de começar</h2><p>Ter esta informação à mão torna a candidatura mais rápida:</p>{ul(["Nome do projecto, contacto e província.", "Problema, público-alvo, solução, fase do produto e sector.", "Ligação de demonstração" + (" ou outra evidência do produto (obrigatória nesta chamada)." if c["via"] == "Fast Track" else ", se existir.")])}</section>
        <section><h2>Como avaliamos</h2><p>A equipa da Incubadora analisa cada candidatura segundo os critérios acima: a clareza do problema, a adequação ao desafio, a disponibilidade da equipa e a fase do produto.</p></section>
        <section><h2>Perguntas frequentes</h2>{faq([("Preciso de criar conta?", "Não. A candidatura tem três passos e demora cerca de 10 minutos."), ("Posso rever antes de enviar?", "Sim. O último passo mostra um resumo que pode corrigir."), ("E se o prazo terminar enquanto preencho?", "A candidatura deixa de poder ser enviada, mas pode copiar o texto que escreveu para não o perder."), ("Quando recebo uma resposta?", "A análise segue o calendário desta chamada. As datas estão acima.")])}<p class="nota">Tem dúvidas sobre esta chamada? {seta(f"{r}contactos/", "Falar com a equipa")}</p></section>
      </div>
      <aside class="ficha__lado" aria-label="Candidatura"><span class="estado" data-estado-texto></span><p><strong>Candidaturas até</strong><br>{c["fecha_txt"]} (hora de Angola)</p>{accao(r, c)}</aside></div>''')
        + '</div>', activo="oportunidades/")


# ---------- campos de formulário ----------
def campo(nome, rotulo, tipo="text", obrig=True, ajuda="", opcoes=None, extra=""):
    opc = "" if obrig else " (opcional)"
    desc = " ".join(([f"{nome}-ajuda"] if ajuda else []) + [f"{nome}-erro"])
    at = f'id="{nome}" name="{nome}" aria-describedby="{desc}"{" required" if obrig else ""} {extra}'
    if tipo == "textarea":
        el = f"<textarea {at}></textarea>"
    elif tipo == "select":
        el = f'<select {at}><option value="">Escolha…</option>' + "".join(f'<option value="{v}">{t}</option>' for v, t in opcoes) + "</select>"
    else:
        el = f'<input type="{tipo}" {at}>'
    return (f'<div class="campo"><label for="{nome}">{rotulo}{opc}</label>{f"<small id={nome}-ajuda>{ajuda}</small>" if ajuda else ""}'
            f'{el}<span class="erro" id="{nome}-erro"></span></div>')


def iguais(xs):
    return [(x, x) for x in xs]


PROVINCIAS = ["Bengo", "Benguela", "Bié", "Cabinda", "Cuando", "Cuanza Norte", "Cuanza Sul", "Cubango", "Cunene", "Huambo", "Huíla",
              "Icolo e Bengo", "Luanda", "Lunda Norte", "Lunda Sul", "Malanje", "Moxico", "Moxico Leste", "Namibe", "Uíge", "Zaire", "Fora de Angola"]
DEMO = '<p class="aviso"><strong>Protótipo de demonstração:</strong> este formulário não envia dados. Use apenas informação de exemplo.</p>'
SEM_JS = '<noscript><p class="aviso aviso--erro">Para preencher este formulário, active o JavaScript no seu navegador.</p></noscript>'


def lido(r):
    return (f'<div class="campo"><label class="marcar" for="dados"><input type="checkbox" id="dados" name="dados" required aria-describedby="dados-erro">'
            f'<span>Li a <a class="seta" href="{r}privacidade/" target="_blank" rel="noopener">informação sobre o tratamento de dados</a>.</span></label><span class="erro" id="dados-erro"></span></div>')


def confirmacao(r, mensagem, depois, rotulo_depois, segundo=None):
    seg = f' {seta(r + segundo[0], segundo[1])}' if segundo else ""
    return (f'<div class="form confirmacao" data-confirmacao tabindex="-1" hidden><h2>{mensagem}</h2><p>Referência: <span class="referencia" data-referencia></span></p>'
            f'<p>{depois}</p><p class="aviso">Demonstração: nenhum dado foi enviado nem registado, e não será enviado e-mail de confirmação.</p>'
            f'<div class="acoes"><a class="btn btn--linha" href="{r}{rotulo_depois[0]}">{rotulo_depois[1]}</a>{seg}</div></div>')


# ================= Candidatura =================
for c in CHAMADAS:
    extra = ""
    if c["via"] == "Fast Track":
        extra = campo("evidencia", "Onde podemos ver o produto a funcionar?", "textarea", ajuda="Uma ligação, um vídeo ou como marcar uma demonstração.")
    pagina(f'oportunidades/{c["slug"]}/candidatar/', f'Candidatura — {c["nome"]}', "Candidatura em três passos, sem criar conta.", lambda r, c=c, extra=extra:
        f'<div {datas(c)}>'
        + topo(r, "Candidatura", c["nome"], f'Três passos, cerca de 10 minutos, sem criar conta. Candidaturas até {c["fecha_txt"]} (hora de Angola).', migalhas=[("oportunidades/", "Oportunidades"), (f'oportunidades/{c["slug"]}/', "← Ficha da chamada")],
               extra='<span class="estado" data-estado-texto></span>')
        + sec(DEMO + SEM_JS
          + '<ol class="passos" aria-label="Progresso"><li>1 · A sua equipa</li><li>2 · A sua solução</li><li>3 · Rever e enviar</li></ol>'
          + f'<form class="form" data-form="candidatura-{c["slug"]}" data-prefixo="CAND" method="post" novalidate>'
          + '<fieldset data-passo><legend>1 · A sua equipa</legend>'
          + campo("projecto", "Nome do projecto", ajuda="Pode ser provisório.") + campo("contacto_nome", "Nome da pessoa de contacto", extra='autocomplete="name"')
          + campo("contacto_email", "E-mail de contacto", "email", ajuda="É para aqui que enviamos as novidades sobre a candidatura.", extra='autocomplete="email"')
          + campo("provincia", "Província ou localização", "select", opcoes=iguais(PROVINCIAS))
          + campo("instituicao", "Instituição de ensino", obrig=False, ajuda="Se a equipa estiver ligada a uma universidade ou escola.")
          + f'<div class="acoes"><button type="button" class="btn btn--blue" data-avancar disabled>Continuar {SETA}</button></div></fieldset>'
          + '<fieldset data-passo hidden><legend>2 · A sua solução</legend>'
          + campo("problema", "Que problema quer resolver?", "textarea", ajuda="Descreva quem o sente e em que situação.")
          + campo("publico", "Para quem é a solução?", ajuda="Ex.: pequenos comerciantes em Luanda.")
          + campo("solucao", "Como o resolve?", "textarea", ajuda="Explique a solução em poucas frases.")
          + campo("fase", "Em que fase está o produto?", "select", opcoes=iguais(["Ideia", "Protótipo", "Produto a funcionar", "Já com utilizadores"]))
          + campo("sector", "Sector", "select", opcoes=iguais(["Agricultura", "Comércio", "Educação", "Energia", "Finanças", "Saúde", "Serviços públicos", "Transportes", "Outro"]))
          + extra + campo("demo", "Ligação de demonstração", "url", obrig=False)
          + f'<div class="acoes"><button type="button" class="btn btn--linha" data-voltar disabled>Voltar</button><button type="button" class="btn btn--blue" data-avancar disabled>Rever respostas {SETA}</button></div></fieldset>'
          + f'<fieldset data-passo hidden><legend>3 · Rever e enviar</legend><p>Confirme as suas respostas. Pode voltar atrás e corrigir o que precisar.</p><p><strong>{c["nome"]}</strong><br>Fecha a {c["fecha_txt"]}.</p><div class="resumo"></div>'
          + lido(r)
          + '<p class="aviso aviso--erro" data-estado-geral role="alert" hidden></p>'
          + '<div class="acoes"><button type="button" class="btn btn--linha" data-voltar disabled>Voltar</button><button type="submit" class="btn btn--blue" disabled>Enviar candidatura</button></div></fieldset></form>'
          + f'<div class="form" data-fechou tabindex="-1" hidden><h2>As candidaturas não estão abertas.</h2>'
            f'<p>Esta chamada recebe candidaturas de {c["abre_txt"]} a {c["fecha_txt"]}. Não é possível enviar fora deste período.</p>'
            f'<div class="acoes"><button type="button" class="btn btn--linha" data-copiar hidden>Copiar o texto que escrevi</button><a class="btn btn--blue" href="{r}oportunidades/">Ver outras chamadas {SETA}</a></div>'
            '<div class="campo" ><textarea hidden aria-label="Texto introduzido" readonly></textarea></div></div>'
          + confirmacao(r, "Candidatura recebida. Obrigado!", "Guarde a referência: vai precisar dela se contactar a equipa. A análise segue o calendário publicado na ficha da chamada.",
                        ("oportunidades/", "Ver outras oportunidades"), ("incubadora/", "Conhecer a Incubadora")))
        + '</div>', activo="oportunidades/", scripts=["formularios.js"])


# ================= Empresas e parceiros =================
def propor(r, t, texto):
    return seta(f"{r}parcerias/propor/?tipo={t}", texto)


pagina("parcerias/", "Empresas e parceiros", "Proponha um desafio, crie uma parceria institucional, acolha equipas nas suas instalações ou encontre soluções digitais para a sua PME.", lambda r:
    topo_foto(r, "", "", "Empresas e parceiros", "As melhores soluções também nascem de boas parcerias.",
              "Empresas, instituições e organismos públicos podem trazer desafios, partilhar conhecimento ou abrir espaço para novas equipas. Escolha a forma de colaborar: o formulário abre já com essa opção.",
              extra=acoes(r, [("parcerias/propor/?tipo=desafio", "Propor um desafio"), ("#formas", "Ver as formas de colaborar")]))
    + sec(cab("Formas de colaborar", "Quatro formas de construir connosco.")
          + cartoes([("01", "Propor um desafio", "<em>Para empresas e organismos públicos.</em> Tem um problema que merece uma nova abordagem? Partilhe-o connosco: avaliamos o desafio e procuramos a equipa certa para uma prova de conceito (piloto).", propor(r, "desafio", "Propor um desafio")),
                     ("02", "Parceria institucional", "<em>Para universidades, associações e empresas.</em> Traga conhecimento, talento, mentoria ou recursos e ajude a fortalecer o ecossistema de inovação.",
                      propor(r, "institucional", "Propor parceria") + propor(r, "patrocinio", "Patrocinar")),
                     ("03", "Incubação nas suas instalações", "<em>Para universidades e incubadoras com espaço.</em> Acolha equipas no seu espaço e aproxime os projectos do contexto real; a Incubadora TIS acompanha o programa.", seta("#onpremises", "Ver como funciona")),
                     ("04", "Soluções digitais para PME", "<em>Para pequenas e médias empresas.</em> Precisa de evoluir digitalmente? Conte-nos o que quer melhorar e procuramos quem o possa resolver.", propor(r, "pme", "Descrever a necessidade"))]), id="formas")
    + sec(cab("Porquê colaborar", "O que a sua organização ganha.")
          + lista([("Soluções testadas no seu contexto", "Antes de investir, vê a solução a funcionar com os seus processos."),
                   ("Acesso a talento", "Equipas angolanas com vontade de resolver o seu problema."),
                   ("Acompanhamento técnico", "A engenharia e a mentoria da TIS acompanham o piloto."),
                   ("Impacto no ecossistema", "Contribui para criar soluções e competências digitais em Angola.")]), "claro")
    + sec(cab("Do desafio ao piloto", "O que acontece depois de propor um desafio.")
          + passos([("Partilha", "Descreve o problema e o resultado que espera."), ("Análise", "A equipa da Incubadora avalia o desafio e responde por e-mail."),
                    ("Ligação", "Procuramos uma equipa com uma solução adequada."), ("Piloto", "Acordamos objectivo, prazo e forma de medir, e o teste arranca.")])
          + f'<p class="nota">Receber um pedido não significa que o piloto está aprovado. Explicamos sempre a decisão. {seta(r + "impacto/", "Ver como avaliamos um piloto")}</p>')
    + sec(cab("Que desafios fazem sentido", "Um bom desafio é concreto.")
          + faz_nao("Faz sentido", ["Um problema que acontece com frequência.", "Um problema com uma forma de medir.", "Um problema em que a sua equipa pode participar no teste."],
                    "Ainda não está pronto", ["Um problema vago (“queremos ser mais digitais”).", "Um problema sem ninguém disponível para acompanhar o piloto."])
          + '<p class="nota"><strong>Exemplo de um bom desafio:</strong> “As nossas 12 lojas demoram 3 dias a fechar o inventário mensal.”</p>', "claro")
    + sec(cab("Da sua parte", "O que pedimos à sua organização.")
          + verificar(["Uma pessoa de contacto para o piloto.", "Acesso ao contexto real do problema, com as regras de confidencialidade acordadas.", "Disponibilidade para avaliar o resultado no fim."]))
    + sec(cab("Incubação no seu espaço", "Acolha equipas nas suas instalações.",
              "Para universidades, incubadoras e organizações com espaço disponível. O parceiro oferece o local; a Incubadora TIS traz o método e o acompanhamento.")
          + lista([("Quem acolhe", "A instituição parceira, com o espaço e os recursos que disponibiliza."),
                   ("Quem acompanha", "A equipa da Incubadora TIS, com um ponto de contacto do parceiro."),
                   ("Como começar", "Peça uma conversa de enquadramento e indique o local e os recursos disponíveis.")])
          + f'<div class="acoes"><a class="btn btn--blue" href="{r}parcerias/propor/?tipo=onpremises">Pedir uma conversa {SETA}</a></div>', "claro", "onpremises")
    + sec(cab("Perguntas frequentes", "Para organizações.")
          + faq([  # A CONFIRMAR: custos, modelo de confidencialidade e prazo de resposta
                 ("Tem custos para a minha organização?", "As condições são acordadas caso a caso, antes de qualquer piloto começar."),
                 ("E a confidencialidade dos nossos dados?", "As regras de confidencialidade são acordadas por escrito antes do piloto."),
                 ("Quanto tempo até termos uma resposta?", "Respondemos por e-mail depois de analisar o pedido."),
                 ("Podemos propor mais do que um desafio?", "Sim. Envie um pedido por desafio, para que cada um seja analisado com o detalhe certo.")]))
    + proximo(r, ("programas/", "Ver os programas para startups"), ("parcerias/propor/?tipo=desafio", "Propor um desafio"), ("parcerias/propor/?tipo=onpremises", "Pedir uma conversa")),
    activo="parcerias/")

TIPOS = [("desafio", "Propor um desafio"), ("institucional", "Parceria institucional"), ("onpremises", "Incubação nas nossas instalações"),
         ("patrocinio", "Patrocínio"), ("pme", "Procuro uma solução digital (PME)")]


def quando(t, html):
    return f'<div data-tipo="{t}" hidden>{html}</div>'


pagina("parcerias/propor/", "Propor colaboração", "Proponha um desafio, uma parceria ou um patrocínio à Incubadora TIS. O formulário adapta-se ao seu pedido.", lambda r:
    topo(r, "Propor colaboração", "Conte-nos como quer colaborar.", "Escolha o tipo de pedido. O formulário mostra apenas os campos necessários para esse caso, e respondemos por e-mail.", migalhas=[("parcerias/", "← Empresas e parceiros")])
    + sec(DEMO + SEM_JS
      + '<form class="form" data-form="proposta" data-prefixo="PROP" method="post" novalidate><fieldset>'
      + campo("tipo", "Tipo de pedido", "select", opcoes=TIPOS)
      + campo("organizacao", "Organização", extra='autocomplete="organization"') + campo("nome", "Nome", extra='autocomplete="name"')
      + campo("email", "E-mail", "email", extra='autocomplete="email"') + campo("telefone", "Telefone", "tel", obrig=False, extra='autocomplete="tel"')
      + quando("desafio", campo("problema", "Que problema quer resolver?", "textarea", ajuda="Quem o sente e com que frequência.")
               + campo("resultado", "Que resultado espera do piloto?", "textarea", ajuda="Ex.: reduzir em metade o tempo de registo."))
      + quando("onpremises", campo("local", "Onde ficariam as equipas? (cidade e instituição)") + campo("recursos", "Que recursos pode disponibilizar?", "textarea", ajuda="Espaço, equipamento, internet, mentores…"))
      + quando("patrocinio", campo("contribuicao", "Que tipo de contribuição propõe?"))
      + quando("pme", campo("procura", "Que solução procura?", "textarea", ajuda="O que quer melhorar no dia-a-dia da empresa."))
      + campo("descricao", "Algo mais que devamos saber?", "textarea", ajuda="Não inclua dados pessoais sensíveis nem informação confidencial.")
      + lido(r) + '<p class="aviso aviso--erro" data-estado-geral role="alert" hidden></p>'
      + '<div class="acoes"><button type="submit" class="btn btn--blue" disabled>Enviar pedido</button></div></fieldset></form>'
      + confirmacao(r, "Pedido recebido. Obrigado!", "Vamos analisar o seu pedido e responder por e-mail. Receber o pedido ainda não significa que o piloto ou a parceria estão aprovados.",
                    ("parcerias/", "Voltar a Empresas e parceiros"), ("incubadora/", "Conhecer a Incubadora"))),
    activo="parcerias/", scripts=["formularios.js"])


# ================= Impacto =================
pagina("impacto/", "Projectos e impacto", "O que a Incubadora TIS mede, como cada piloto é avaliado e onde vão ser publicados os resultados, com data e fonte.", lambda r:
    topo(r, "Projectos e impacto", "A inovação vê-se naquilo que conseguimos construir.",
         "Acompanhamos cada projecto desde o problema até ao resultado. Ainda não temos projectos concluídos para mostrar; aqui explicamos o que vamos medir e como avaliamos cada piloto.",
         extra=acoes(r, [("parcerias/propor/?tipo=desafio", "Propor um desafio"), ("impacto/projecto-exemplo/", "Ver uma ficha de exemplo")]))
    + sec(cab("O que acompanhamos", "Quatro sinais de que uma solução está a avançar.")
          + lista([("Problemas compreendidos", "Quantos problemas foram confirmados com utilizadores reais, por período."),
                   ("Soluções experimentadas", "Quantos pilotos aconteceram em contexto real, e o que foi testado."),
                   ("Conhecimento desenvolvido", "Quantas pessoas concluíram o acompanhamento de mentoria e engenharia."),
                   ("Ligações criadas", "Quantas equipas e organizações passaram a trabalhar em conjunto.")])
          + '<p class="nota">Estes indicadores ainda não foram medidos. Cada número publicado terá período, descrição e fonte.</p>')
    + sec(cab("Como avaliamos um piloto", "Do problema ao resultado, em três passos.")
          + passos([("Acordar", "A organização e a equipa definem o problema, o resultado esperado, o prazo e a forma de medir."),
                    ("Testar", "A solução é usada em contexto real, com acompanhamento da TIS."),
                    ("Registar", "O resultado é registado com data e fonte, e só é publicado com autorização das partes.")]), "claro")
    + sec(cab("Porque ainda não há números", "Porque esta página ainda não tem resultados.",
              "A Incubadora está a começar. Preferimos mostrar o método a publicar números que ainda não existem. Os primeiros resultados aparecem aqui quando os primeiros pilotos terminarem e as organizações autorizarem a publicação."))
    + sec(cab("Como publicamos", "As nossas regras de publicação.")
          + cartoes([("", "Com data", "Cada número diz a que período se refere.", ""),
                     ("", "Com fonte", "Explicamos como foi medido.", ""),
                     ("", "Com autorização", "Só publicamos casos que a equipa e a organização aprovaram.", "")]), "claro")
    + sec(cab("Projectos", "Os primeiros casos vão aparecer aqui.",
              "Quando um piloto terminar e as partes autorizarem, publicamos a ficha do projecto: problema, solução, organização e resultado.")
          + f'<div class="acoes"><a class="btn btn--linha" href="{r}impacto/projecto-exemplo/">Ver como será uma ficha (exemplo fictício)</a></div>')
    + proximo(r, ("oportunidades/", "Explorar oportunidades"), ("parcerias/propor/?tipo=desafio", "Propor um desafio"), ("parcerias/propor/?tipo=institucional", "Propor uma parceria institucional")),
    activo="impacto/")

pagina("impacto/projecto-exemplo/", "Projecto de exemplo", "Modelo de ficha de projecto da Incubadora TIS, com dados fictícios.", lambda r:
    topo(r, "Ficha de projecto · Exemplo fictício", "Controlo de stock para pequenas lojas.",
         "Um exemplo de como vamos apresentar cada projecto: quem participou, o que foi testado e que resultado se obteve.", migalhas=[("impacto/", "← Projectos e impacto")],
         extra='<p class="destaques"><span>Sector: Comércio</span><span>Programa: Fast Track</span><span>Etapa: Validação</span></p>')
    + sec('<p class="aviso">Este projecto, a startup e a organização não existem. Servem apenas para mostrar o modelo da ficha.</p>'
          + cab("O problema", "Lojas que registam o stock em papel ficam sem produtos sem dar conta.")
          + lista([("Startup", "Constrói e adapta a aplicação de registo de stock."),
                   ("Organização", "Disponibiliza uma loja para o teste e confirma os dados."),
                   ("TIS", "Mentoria, apoio de engenharia e acompanhamento da medição."),
                   ("Estado", "Piloto em curso."),
                   ("O que está a ser testado", "Se o registo no telemóvel reduz as faltas de stock."),
                   ("Resultado", "Ainda sem resultado publicado. Quando existir, terá data e fonte.")])
          + f'<div class="acoes"><a class="btn btn--blue" href="{r}parcerias/propor/?tipo=desafio">Propor um desafio semelhante {SETA}</a><a class="btn btn--linha" href="{r}programas/fast-track/">Explorar Fast Track</a></div>'),
    activo="impacto/")


# ================= Contactos, privacidade, 404 =================
pagina("contactos/", "Contactos", "Fale com a equipa da Incubadora TIS ou encontre o caminho mais rápido para candidaturas, desafios e parcerias.", lambda r:
    topo(r, "Contactos", "Tem uma ideia? Um desafio? Vamos falar.",
         "Diga-nos o que procura. Para algumas situações há um caminho mais rápido: escolha abaixo antes de escrever.")
    + sec(cab("Antes de escrever", "Há um caminho mais rápido para si?")
          + lista([("Quero candidatar-me a um programa", "A candidatura é feita na própria chamada. " + seta(f"{r}oportunidades/", "Explorar oportunidades")),
                   ("Quero propor um desafio ou uma parceria", "O formulário pede só o necessário. " + seta(f"{r}parcerias/propor/", "Propor colaboração")),
                   ("Não sei que programa é para mim", "Três perguntas para decidir. " + seta(f"{r}programas/#escolher", "Comparar programas")),
                   ("Outra questão", "Use o formulário abaixo. Respondemos por e-mail.")]), "claro")
    + sec(cab("Formulário de contacto", "Escreva-nos.")
      + '<p class="aviso">Canal institucional (e-mail, telefone e morada) por confirmar.</p>' + DEMO + SEM_JS
      + '<form class="form" data-form="contacto" data-prefixo="CONT" method="post" novalidate><fieldset>'
      + campo("nome", "Nome", extra='autocomplete="name"') + campo("email", "E-mail", "email", extra='autocomplete="email"')
      + campo("assunto", "Motivo do contacto", "select", opcoes=iguais(["Dúvida sobre uma chamada", "Informação sobre programas", "Imprensa", "Comunidade e eventos", "Dados pessoais", "Outro"]))
      + campo("mensagem", "Mensagem", "textarea", ajuda="Não envie dados sensíveis (documentos de identificação, dados de saúde, palavras-passe ou dados bancários).")
      + '<p class="aviso aviso--erro" data-estado-geral role="alert" hidden></p>'
      + '<div class="acoes"><button type="submit" class="btn btn--blue" disabled>Enviar mensagem</button></div></fieldset></form>'
      # A CONFIRMAR: prazo de resposta em dias úteis
      + confirmacao(r, "Mensagem recebida. Obrigado!", "Vamos responder para o e-mail que indicou.", ("./", "Voltar ao início"), ("oportunidades/", "Explorar oportunidades"))
      + '<p class="nota">Depois de enviar, recebe uma referência no ecrã e a equipa responde para o e-mail que indicou.</p>'),
    scripts=["formularios.js"])

pagina("privacidade/", "Privacidade", "Como a Incubadora TIS trata os dados que escreve neste site.", lambda r:
    topo(r, "Privacidade", "Como tratamos os seus dados.", "O que acontece à informação que escreve neste site, explicado de forma simples.")
    + sec('<p class="aviso">Rascunho por validar pelo Jurídico e pelo Digital Office. Ainda não é um aviso de privacidade aprovado.</p>'
          '<h2>Neste protótipo</h2><p class="pg-sec__intro">Os formulários não enviam dados. O que escreve fica apenas nesta sessão do seu navegador, para não se perder se recarregar a página, e é apagado quando conclui o envio de demonstração ou fecha o separador.</p>'
          + '<p class="pg-sec__intro">O site carrega tipos de letra e bibliotecas de serviços externos (Google Fonts e, na página inicial, jsDelivr), que recebem o endereço IP de quem visita.</p>'
          + '<h2>A definir antes da publicação</h2>'
          + lista([("Responsável pelo tratamento", "Por confirmar."), ("Para que usamos os dados", "Analisar candidaturas, propostas e pedidos de contacto."),
                   ("Que dados recolhemos", "Apenas os campos de cada formulário."), ("Quem tem acesso", "Equipa autorizada da Incubadora (perfis por definir)."),
                   ("Durante quanto tempo", "Por confirmar."), ("Os seus direitos e como os exercer", "Canal por confirmar.")])
          + f'<p class="nota">Tem uma pergunta sobre os seus dados? Escolha o motivo “Dados pessoais”. {seta(r + "contactos/", "Falar com a equipa")}</p>'))


def nao_encontrada(r):
    return (topo(r, "Erro 404", "Esta página não existe, mas o caminho continua.", "O endereço pode ter mudado ou ter sido escrito com um erro. Experimente um destes destinos:",
                 extra=f'<div class="acoes"><a class="btn btn--blue" href="{r}./">Voltar ao início {SETA}</a><a class="btn btn--outline" href="{r}oportunidades/">Explorar oportunidades</a><a class="btn btn--outline" href="{r}programas/">Conhecer os programas</a></div>'))


# A 404 é servida em qualquer profundidade, por isso usa caminhos a partir da raiz do GitHub Pages.
pagina("404.html", "Página não encontrada", "Página não encontrada.", nao_encontrada, base="/TIS-TESTE-7/")
print("Páginas geradas.")
