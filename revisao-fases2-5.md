# Revisao das Fases 2 a 5 (economia, seguranca, travamentos, simplificacao)

## Correcoes aplicadas (sem mudar o comportamento esperado)
1. Distancia nos remotes de compra: RequestBuy ("machine") e RequestBuyModel agora recusam pedidos se o personagem estiver a mais de 16 studs do pad correspondente (Slot_1..6 / Slot_7). Antes qualquer cliente podia comprar de qualquer lugar. Os prompts do Studio ja limitam a 12 studs.
2. Limite de taxa nas compras: buyLimiter de 15 compras/s por jogador em MachineService e ModelService.
3. Moeda/valor: EconomyService passou a limitar o nivel da Mesa a no minimo 1 ao calcular o poder de clique (evita clique negativo com dado corrompido).
4. Limpeza: removeu-se codigo morto (MachineService.getSlot e EconomyService.spendTokens) e o bucket de clique e limpo quando o jogador sai.
5. Holograma: a transparencia inicial agora e 1 (antes 0.35), para o Tween de entrada funcionar.
6. DataService.merge: agora valida o tipo dos campos vindos do save; campo com tipo errado (ex.: machines ou tokens corrompidos) volta ao padrao. Antes um save assim podia gerar erro no laco de economia e parar a renda de todos.

## Teste apos as correcoes (Play)
- 40 cliques -> 800 dados.
- RequestBuy("machine","mesa") disparado longe do plot: recusado (dados continuaram 800).
- Personagem movido ao Slot_1 e pedido repetido: comprou Mesa nivel 2 (dados 700), toast correto.
- RequestBuyModel longe do Slot_7: recusado sem mensagem.
- RequestBuyModel junto ao Slot_7: "Faltam tokens: 1.50K".
- Output sem erros (so o aviso esperado de DataStore em memoria).
- Lugar salvo (versao 16).

## Riscos que ficaram (nao corrigidos agora)
- DataService usa SetAsync sem trava de sessao (UpdateAsync). Se o mesmo jogador entrar em dois servidores ao mesmo tempo, o ultimo save pode sobrescrever o outro. Corrigir exige UpdateAsync com lock; deixar para a fase de robustez/publicacao.
- RobotService atualiza 4 CFrames por robo a cada frame no servidor (ate 12 robos x 8 plots = 384 escritas/frame no pior caso). Nos testes nao houve travamento; so otimizar se aparecer lentidao em servidor cheio.
- Custo de Mesa/Esteira/GPU Basica/Servidor em Dados e GPU Avancada/Robo/modelos em Tokens e decisao registrada (nao e bug).
