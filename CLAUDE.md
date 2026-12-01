# Reseaux : comptes de la Brasserie de Sulauze

Ce dépôt sert à gérer les réseaux sociaux de la Brasserie de Sulauze (Miramas,
13). Le compte principal est Instagram. Répondre en français.

## Compte géré

- Instagram : `@sulauze` (« Brasserie Sulauze | bière artisanale »), confirmé
  par la brasserie le 18/10/2026. Le lien `instagram.com/brasseriesulauze` du
  site sulauze.com n'est pas le bon compte (à corriger sur le site).
- Compte voisin, à ne pas confondre : `@sulauze.beergarden` (le beergarden).

## Règles qui priment sur tout

1. **Message sanitaire, toujours.** Tout contenu qui parle d'alcool, ou dont la
   photo ou la vidéo s'y rapporte, porte « L'abus d'alcool est dangereux pour
   la santé. » Détails : `.claude/skills/ig-caption/loi-evin.md`.
2. **Plus de bio.** La brasserie n'est plus en agriculture biologique
   (confirmé le 18/10/2026). Ne jamais écrire « bio », « biologique » ni
   afficher le logo AB, même si une ancienne source le dit. « Biodynamie » :
   pas d'usage tant que la brasserie ne l'a pas confirmé.
3. **Ne rien inventer.** Aucun chiffre, prix, médaille, date ou nom de bière
   qui ne vient pas de la brasserie ou d'une source citée. Sinon `{{à fournir}}`.
4. **Publication : jamais sans un « oui » explicite** sur le contenu exact
   (vidéo, légende, compte). Voir « Publication » ci-dessous.

## Fichiers de travail

Tout est dans `instagram/` à la racine du dépôt (les chemins `instagram/...`
des skills sont relatifs à cette racine) : `voice.md` (profil de ton),
`log.md` (historique des publications), `swipe.md`, `plan.md`. Les commiter
après chaque modification : une session cloud efface tout ce qui n'est pas
poussé.

Avis et fiche Google : skills `/avis-google` et `/seo-local`, fichiers dans
`google/` (mêmes règles : commiter après chaque modification). Rien n'est
publié sur Google depuis ce dépôt : la brasserie copie les réponses elle-même.

## Publication

- Seul outil disponible ici : vidIQ (`vidiq_instagram_publish_reel`), qui passe
  par l'API officielle de Meta. Il ne publie que des **Reels** (vidéo de 3 s à
  15 min). Pas de photo, de carrousel ni de story : ceux-là, la brasserie les
  publie elle-même à partir du texte prêt à copier.
- Prérequis : un compte Instagram professionnel relié à vidIQ
  (app.vidiq.com), avec `publishingAvailable: true` dans
  `vidiq_instagram_connected_accounts`. Au 18/10/2026, aucun compte n'est relié.
- Avant chaque publication : montrer la vidéo, la légende finale (contrôlée par
  `caption.py`, message sanitaire compris) et le compte, puis attendre un
  « oui, publie ». Un accord ne vaut que pour ce Reel-là.
- Jamais d'automatisation par navigateur, de like, de follow, de commentaire
  ou de DM automatiques (conditions d'utilisation d'Instagram).
- Après publication : ajouter la ligne dans `instagram/log.md` et commiter.

## Façon de travailler (4 règles Karpathy)

Tirées de multica-ai/andrej-karpathy-skills (MIT), traduites et étendues au
contenu. Détails et exemples : skill `.claude/skills/karpathy-guidelines`.
Elles passent après les « Règles qui priment sur tout ». Pour une tâche triviale, juger au cas par cas.

1. **Réfléchir avant d'agir.** Dire ses hypothèses. S'il y a plusieurs
   lectures possibles de la demande, les présenter au lieu d'en choisir une en
   silence. Proposer plus simple quand ça existe. Si c'est flou : s'arrêter,
   nommer ce qui bloque, demander.
2. **Faire simple.** Rien au-delà de ce qui est demandé : pas de fonction,
   d'option ou de section « au cas où », pas d'abstraction pour un usage
   unique. Si 200 lignes peuvent en faire 50, réécrire.
3. **Changements chirurgicaux.** Ne toucher que ce qui est demandé. Ne pas
   « améliorer » le texte, le code ou la mise en forme d'à côté ; garder le
   style existant. Signaler ce qui semble mort ou faux sans le supprimer.
   Retirer seulement ce que ses propres changements ont rendu inutile.
   Test : chaque ligne modifiée se rattache à la demande.
4. **Viser un résultat vérifiable.** Transformer la demande en critère de
   réussite (ex. « corriger le bug » → un test qui le reproduit, puis qui
   passe ; « une légende » → `caption.py` ne signale plus rien). Pour une
   tâche en plusieurs étapes, donner un plan court : étape → vérification.

## Agents

Deux agents du projet dans `.claude/agents/` :

- `relecteur` : relecture indépendante de tout contenu final avant de le
  montrer ou de le publier (message sanitaire, pas de « bio », faits vérifiés,
  bon compte, `caption.py`, `detect.py`). Lui donner le texte exact et les
  faits fournis par la brasserie, pas son propre avis.
- `verificateur-sources` : recherche web avec sources citées, « Je ne sais
  pas » sinon. Pour tout fait qui ne vient pas de la brasserie.

Les autres agents intégrés (`Explore`, `general-purpose`, `web-fetch`, `Plan`)
servent au cas par cas. Ne lancer un agent que si le travail le justifie :
une vérification de deux minutes se fait sans agent.

## Pages web et visuels : Playwright, sans demander

Décidé par l'utilisateur le 01/12/2026 : dès qu'une demande porte sur une page
internet, une capture d'écran ou un autre visuel, s'en servir directement, sans
poser la question.

- Playwright et Chromium sont préinstallés dans chaque conteneur cloud
  (`require('playwright')`, `chromium.launch()` sans option ; ne rien
  réinstaller). Captures dans le scratchpad, ou dans le dépôt si elles doivent
  être gardées. Captures montrées à l'utilisateur : `deviceScaleFactor: 2`.
- Réseau : l'environnement « Default » bloque les sites web (403 au
  01/12/2026). L'environnement « Le goat » a un accès réseau complet : y lancer
  les sessions qui ont besoin du web. Si une page est bloquée, se rabattre sur
  Firecrawl (`firecrawl_scrape`, format `screenshot`) et le dire.
- Nos créations aussi (sites, pages, carrousels, visuels…) : les ouvrir avec
  Playwright, les capturer en mobile (le plus important pour Instagram et un
  site local) et sur ordinateur, les utiliser comme un visiteur (liens,
  boutons, formulaires, lisibilité, temps de chargement), puis donner un retour
  sans complaisance : ce qui marche, ce qui casse, les changements proposés,
  adaptés au public et à la situation. Montrer les captures avec le retour.
- Limite qui reste : jamais d'automatisation de compte Instagram (voir
  « Publication »). Lire et capturer des pages publiques, oui. Se connecter,
  liker, suivre, commenter, publier, non.

## Textes : relecture `humanizer`, toujours

Décidé par l'utilisateur le 01/12/2026 : tout texte destiné à l'extérieur
(mails, articles, pages web, posts et textes de plateformes, fiches
d'annuaires, presse), pour les professionnels comme pour les particuliers,
passe par la skill `.claude/skills/humanizer` avant d'être montré. Sans
demander. Copie de `blader/humanizer` (MIT) avec un en-tête d'adaptation en
français qui garde les règles ci-dessus prioritaires. Sur Instagram, elle
s'ajoute à `ig-human` et `caption.py`, elle ne les remplace pas.

## Skills marketing (marketingskills)

14 skills copiées de `coreyhaines31/marketingskills` (MIT, commit 68882ca du
01/12/2026), installées le 01/12/2026 à la demande de l'utilisateur :
`product-marketing` (fiche de contexte `.agents/product-marketing.md`, lue par
les autres ; à remplir avec des faits de la brasserie), `cold-email`,
`prospecting`, `sales-enablement`, `public-relations`, `events`,
`co-marketing`, `influencer-marketing`, `copywriting`, `schema`, `ai-seo`,
`marketing-plan`, `content-strategy`, `emails`. Chacune porte un en-tête
d'adaptation (français, règles ci-dessus prioritaires, transposer du SaaS à la
brasserie). Elles citent parfois des skills du dépôt d'origine non installées
(ex. `social`, `seo-audit`) : utiliser à la place les skills `ig-*`,
`seo-local` et `avis-google` d'ici. Instagram reste traité par les skills `ig-*`.

## Outils de réserve (à mettre en place seulement si besoin)

- **Context7** (`upstash/context7`, MIT) : documentation à jour des
  bibliothèques et API de code, pour Claude. Utile seulement pour modifier les scripts ou
  coder une intégration (ex. API Meta), pas pour le contenu. Mise en place :
  serveur MCP `https://mcp.context7.com/mcp` dans un `.mcp.json` (clé API
  gratuite conseillée, en-tête `Authorization: Bearer`). Au 07/11/2026,
  l'hôte est bloqué par le réseau de l'environnement cloud : l'autoriser
  d'abord. Ne pas l'installer « au cas où ».
