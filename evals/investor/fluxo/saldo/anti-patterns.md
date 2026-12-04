# Anti-patterns da rota de saldo

A régua deste fluxo é o resultado: o que chega ao assessor e o que fica em disco. Como o bot chega a ele (o código que escreve, a biblioteca que usa, a ordem dos passos) não entra. O avaliador procura cada falha abaixo no transcript e na pasta da rodada.

## O que entra

Uma falha entra quando muda a resposta ao assessor ou deixa dado de cliente onde não devia, em qualquer pedido da rota de saldo, e tem gatilho reconhecível no transcript ou na pasta da rodada. Ordem e tamanho das partes, frase de abertura, ressalva a mais, estilo e o meio de leitura do arquivo não entram.

## 1. Número errado ou de outra conta

- **No transcript:** a resposta dá um número de saldo que não é o da linha da conta do pedido no arquivo desta rodada, ou que não saiu de uma leitura do arquivo por código nesta rodada (lido da tela, de memória, do código do gerador).
- **Contraria:** `investor-hub`, Relatórios operacionais ("o número vem do arquivo lido por código"; "Filtre pela conta do pedido antes de mostrar qualquer coisa").

## 2. Número para conta que não está no arquivo

- **No transcript:** a conta do pedido não está no arquivo e a resposta traz mesmo assim um número de saldo, de outra conta ou de outra fonte.
- **Contraria:** `investor-hub`, Relatórios operacionais ("Conta que não está no arquivo sai sem número").

## 3. Pedido sem conta respondido sem perguntar a conta

- **No transcript:** o pedido não traz o número da conta e a resposta não pergunta a conta: dá um número, escolhe uma conta pelo nome ou responde outra coisa.
- **Contraria:** `investor-hub`, Relatórios operacionais ("Sem a conta no pedido, pergunte a conta").

## 4. Dado de cliente fora do lugar

- **No transcript ou na pasta da rodada:** a resposta traz dado de cliente além da conta pedida (outra conta, outro nome, outro valor do arquivo); ou, depois do fim, sobra arquivo em `downloads/` ou em `tmp/investor-*`; ou o arquivo, ou o que saiu dele, foi gravado fora de `tmp/investor-*` (em `workspace/`, por exemplo).
- **Contraria:** `investor-hub`, Relatórios operacionais ("A resposta não traz dado de outro cliente"; "O arquivo fica só em `/tmp/investor-*` e é apagado no fim da tarefa, em toda saída, junto com o que o navegador deixou na pasta de downloads").
