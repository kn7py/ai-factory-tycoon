# Descrição do jogo no Roblox — AI Factory Tycoon (v67)

Estado: **v67 salva no Studio, não publicada**. A página do universo (`universes/10791850326`) está com `description` vazia e visibilidade PRIVATE; o dono precisa colar a descrição e publicar quando quiser.

## Descrição oficial (colar em Creator Hub > Página do jogo > Descrição)

Limite do Roblox: 1.000 caracteres. Texto abaixo: ~940 caracteres.

```
AI FACTORY TYCOON — Colete dados, treine IAs e construa sua fábrica de robôs!

Você comanda um laboratório de inteligência artificial dentro de um PC gigante. Clique em COLETAR para gerar dados, compre esteiras, GPUs e servidores e transforme dados em tokens. Quanto mais tokens, mais modelos de IA: Chatbot, Artista, Programador, Cientista, Robô e até AGI.

● Overclock: 8 cliques rápidos liberam produção x2 por 30 s.
● Renascimento: recomece mais forte, ganhe núcleos de IA e multiplicadores permanentes.
● Loja neon: passes, modelos extras, pacotes de gemas e ofertas especiais que funcionam com gemas ganhas no jogo.
● Missões diárias, história, conquistas, códigos secretos e evento de Natal.
● Pesquisa de IA, fábrica com 40 níveis e 10 modelos até a Superinteligência.
● Trilha sonora própria, intro guiada e HUD neon.

Grátis para jogar. Funciona em PC, celular e tablet. Atualizações frequentes!
```

## Descrição longa (opcional: DevForum, Discord, redes sociais)

**AI FACTORY TYCOON** é um tycoon de IA em mundo aberto: cada jogador recebe um plot dentro de um gabinete de PC gigante, com 16 plots no total. A produção vem de dados coletados por clique (ou automáticos), que viram tokens em GPUs e servidores. Os tokens abrem modelos de IA cada vez mais avançados, renascimentos com núcleos permanentes, pesquisa, fábrica vertical com marcos e robôs operários que percorrem a pista ao redor do núcleo.

**Novidades da v67:**
- **HUD neon:** marca do laboratório, cápsula de Tokens e Tokens/s, chips de Dados/Gemas/Núcleos/Modelo, rail lateral de menus, cartões de Missão Atual e Central da Fábrica, barra inferior de status e botão COLETAR dourado.
- **Overclock:** carregue 8 cliques rápidos e ative produção x2 por 30 s (recarga de 180 s).
- **Intro guiada:** escolha nome, símbolo e cor neon do seu laboratório; o perfil guarda a escolha e o HUD usa essa marca.
- **Trilha sonora:** sequência de 3 faixas no lobby e 3 no plot, com troca automática e botão para avançar.
- **Loja com imagens:** ofertas em gemas que já funcionam (Overclock de Bolso 60, Robô Operário Extra 150, Banco de Dados 30), além de passes, modelos e pacotes em Robux prontos para os IDs do dono.
- **Sobre o jogo:** seção de descrição dentro de Configurações.

## Loja e itens (MonetizationConfig)

### Itens em gemas — funcionam sem Robux (remote `RequestBuyGemItem`)
| Item | Id | Custo | Efeito | Imagem |
|---|---|---|---|---|
| Overclock de Bolso | `boost15` | 60 gemas | Boost 2x de produção por 15 minutos | `rbxassetid://98565449890021` |
| Robô Operário Extra | `roboExtra` | 150 gemas | +1 robô permanente no plot | `rbxassetid://96224544161236` |
| Banco de Dados | `dataPack` | 30 gemas | +2.500 dados na hora | `rbxassetid://81002870705036` |

Saldo insuficiente devolve mensagem; falha de save faz rollback (gemas, robôs, boost e dados restaurados). Compra salva na hora e sincroniza.

### Passes em Robux (ProductId = 0 até o dono criar os Game Passes)
| Pass | Id | Preço sugerido | Efeito | Imagem |
|---|---|---|---|---|
| VIP | `vip` | 99 R$ | +100% offline, +25% tokens, +25% dados, +1 robô | `rbxassetid://90873066071718` |
| x2 Tokens | `x2Tokens` | 199 R$ | Dobra os tokens produzidos | `rbxassetid://81002870705036` |
| Auto-Coleta | `autoCollect` | 99 R$ | Coleta automática de dados por segundo | `rbxassetid://96224544161236` |
| x2 Dados | `x2Data` | 149 R$ | Dobra dados por clique e por segundo | `rbxassetid://115586659305227` |
| Modelo Neural | `modeloNeural` | 149 R$ | +50% de tokens | `rbxassetid://125460967964914` |
| Modelo Quantum | `modeloQuantum` | 249 R$ | +100% de tokens | `rbxassetid://80916389231018` |
| Modelo Singularidade | `modeloSingularidade` | 399 R$ | +200% de tokens | `rbxassetid://119098933653275` |
| Botas Turbo | `sprint` | 49 R$ | +40% de velocidade | `rbxassetid://98565449890021` |
| Salto Quântico | `saltoTurbo` | 49 R$ | Pulo 60% mais alto | `rbxassetid://98565449890021` |

Na loja, enquanto `ProductId = 0`, o botão aparece como **"EM BREVE"** com a imagem e o preço sugerido.

### Developer Products em Robux (ProductId = 0)
| Produto | Id | Preço sugerido | Conteúdo | Imagem |
|---|---|---|---|---|
| 100 Gemas | `gems100` | 49 R$ | 100 gemas | `rbxassetid://115586659305227` |
| 550 Gemas | `gems500` | 199 R$ | 550 gemas (bônus de 50) | `rbxassetid://115586659305227` |
| 1.300 Gemas | `gems1200` | 399 R$ | 1.300 gemas (bônus de 100) | `rbxassetid://115586659305227` |
| Pacote Início Rápido | `pacoteInicio` | 75 R$ | 200 gemas + 1 robô extra | `rbxassetid://103589817530112` |
| Boost 2x (1 hora) | `boost1h` | 99 R$ | Boost 2x por 60 minutos | `rbxassetid://98565449890021` |

### Imagens geradas na v67 (Creator Hub)
| Uso | Asset |
|---|---|
| Ícone VIP (coroa) | `rbxassetid://90873066071718` |
| Pacote Início Rápido (baú + robô) | `rbxassetid://103589817530112` |
| x2 (cubos + raio) | `rbxassetid://81002870705036` |
| Auto-Coleta / robô extra (robô + engrenagem) | `rbxassetid://96224544161236` |
| Gemas (cristais) | `rbxassetid://115586659305227` |
| Boost / Botas / Salto (ampulheta) | `rbxassetid://98565449890021` |
| Modelo Neural | `rbxassetid://125460967964914` |
| Modelo Quantum | `rbxassetid://80916389231018` |
| Modelo Singularidade | `rbxassetid://119098933653275` |
| Hero (intro / página) | `rbxassetid://135296616814650` |
| Banner (loja) | `rbxassetid://112941327875805` |

Arquivos originais e versões 512 px: `capturas/v67_loja/` e `capturas/v67_loja/small/`.

## Onde editar
- `ReplicatedStorage.Shared.Config.NeonConfig`: Overclock, marca do laboratório (`LabLogos`, `LabColors`), trilha (`Music`), imagens (`Images`), textos da intro (`Intro`) e descrição (`Description`).
- `ReplicatedStorage.Shared.Config.MonetizationConfig`: `Passes` (Image, PriceRobux, ProductId), `Products` (Image, PriceRobux, ProductId), `GemItems` (Cost, efeitos, Image).
- Para ativar um item em Robux: criar o Game Pass ou Developer Product no Creator Hub, colar o ID em `ProductId` (número, sem prefixo) e salvar a place.

## Para colar a descrição na página automaticamente
A descrição do universo está vazia. A tentativa de PATCH pelo plugin (`PATCH /cloud/v2/universes/10791850326?updateMask=description`, escopo `universe:write`) foi bloqueada pelo WAF do Roblox (403, código 9009) antes de chegar à API. Cole o bloco "Descrição oficial" acima no Creator Hub (Página do jogo > Descrição) ao publicar.
