## Fase 4 — Modelos e salas: concluída
- Criado: Services.ModelService (novo modulo) com compra do proximo modelo (prompt no Slot_7), holograma acima do processador, salas RoomArtista (nivel 2) e RoomCientista (nivel 4), atualizacao de requisitos das maquinas via MachineService.refresh.
- Boot atualizado com ModelService.init/start.
- Teste em Play com custos temporarios (Artista/Programador/Cientista = 1 token) apenas para validar o fluxo; custos restaurados para 1500/12000/90000 depois.
  - 55 cliques + servidor; compras por RequestBuyModel: Artista, Programador, Cientista. Tokens/s subiu de 3/s para 5/s.
  - Holograma: "Modelo: Cientista", "+110% tokens", cor dourada.
  - RoomArtista e RoomCientista: "SALA LIBERADA".
  - Slot_5: "GPU Avançada -> Comprar - 15.0K" (desbloqueada com Cientista). Slot_6 segue bloqueado ate o modelo Robô. Slot_7: "Treinar Modelo -> Comprar: Robô - 700K".
- Sem erros no Output.
- Custos do ModelConfig restaurados aos valores do prompt.
