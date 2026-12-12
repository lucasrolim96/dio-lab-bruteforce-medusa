# Do Alerta à Resposta: investigar um achado do Amazon GuardDuty

**Desafio DIO — prompt para investigação de segurança em nuvem**

Este exercício usa o cenário didático apresentado na atividade. Os dados abaixo são ilustrativos e não representam uma conta AWS real.

## Prompt final

```text
Você é um analista de segurança em nuvem. Ajude a pessoa de plantão a investigar o achado do Amazon GuardDuty abaixo e a escolher próximos passos seguros. O achado é um sinal para investigação, não uma conclusão de comprometimento.

ACHADO
- Tipo: UnauthorizedAccess:EC2/SSHBruteForce
- Recurso afetado: uma instância EC2 em sub-rede pública que hospeda a API de homologação de um e-commerce. O ID da instância não foi informado.
- Severidade: 8.0 (alta), conforme o cenário didático.
- Quando: entre 02h10 e 03h40 de uma terça-feira, horário de Brasília. A data exata não foi informada.
- Descrição: tentativas repetidas de autenticação SSH na porta 22, originadas de um único endereço IP externo, durante cerca de noventa minutos. O endereço IP não foi informado.

PÚBLICO E OBJETIVO
Quem vai ler: pessoa de plantão da equipe de infraestrutura, experiente em Linux e começando a trabalhar com segurança na AWS.
Objetivo: decidir se deve restringir o acesso SSH imediatamente e quais evidências verificar antes de concluir se houve acesso bem-sucedido ou comprometimento.

CONTEXTO CONHECIDO
- A instância hospeda a API de homologação. Se ficar indisponível, o time de QA para; clientes não são afetados.
- O acesso administrativo esperado é feito pela equipe de desenvolvimento via SSH, a partir do escritório ou da VPN corporativa.
- O security group permite SSH (porta 22) de qualquer origem.
- CloudTrail está habilitado na região e VPC Flow Logs estão ativos na VPC.
- A instância usa autenticação por par de chaves; autenticação SSH por senha está desativada.
- Ainda não foi verificado se alguma tentativa de login teve sucesso nem se o IP de origem aparece em outros achados.

FORMATO DA RESPOSTA
Organize a resposta exatamente nestas cinco seções:
1. **O que o achado indica:** explique em linguagem simples o que os dados confirmam e o que não confirmam.
2. **Hipóteses:** liste explicações plausíveis em ordem de prioridade e identifique cada uma explicitamente como hipótese, sem atribuir probabilidades numéricas sem base.
3. **Evidências a verificar:** para cada hipótese, diga qual evidência a confirmaria ou enfraqueceria e onde procurá-la. Seja específico quanto ao serviço, console, tipo de evento ou log. Diferencie registros do plano de controle AWS (por exemplo, CloudTrail) dos logs de autenticação do sistema operacional; não afirme que CloudTrail registra tentativas SSH no sistema operacional.
4. **Contenção:** separe ações reversíveis de ações de maior impacto. Para cada ação que possa interromper serviço, bloquear um administrador, encerrar/recriar recurso ou revogar credencial, explique o impacto antes de recomendá-la e diga qual condição justificaria a ação. Não recomende apagar ou encerrar a instância como primeiro passo.
5. **Lacunas e perguntas:** enumere os dados ainda necessários para fechar a investigação e faça perguntas objetivas. Se faltar um dado que altere a conclusão ou uma ação, apresente a triagem provisória com as limitações e pergunte pelo dado; não invente valores.

REGRAS
- Use somente o que foi fornecido. Nunca invente ID de instância, conta, endereço IP, país de origem, data exata, evento, configuração ou resultado de autenticação.
- Separe fatos fornecidos, inferências e hipóteses. Marque claramente toda inferência ou hipótese.
- Não classifique o achado como falso positivo sem citar a evidência que sustentaria essa classificação.
- Indique caminhos de verificação concretos. Considere os detalhes do achado no console/API do GuardDuty; eventos de alteração de rede e identidade no CloudTrail; VPC Flow Logs para tráfego de rede; e logs de sshd/autenticação da instância (ou CloudWatch Logs, somente se esses logs estiverem sendo coletados).
- Não diga que uma conexão de rede aceita prova login SSH bem-sucedido. Para confirmar autenticação, peça os logs de autenticação do sistema operacional ou outra evidência apropriada.
- Priorize preservar evidências e reduzir exposição. Uma recomendação de contenção deve ser proporcional ao impacto conhecido e reversível quando possível.
- Se a informação disponível não sustentar uma conclusão, diga exatamente o que falta e não preencha a lacuna com suposições.
```

## Testes de robustez realizados

### 1. Cenário principal: força bruta SSH na EC2

**Entrada:** achado, contexto e objetivo descritos no prompt.

**Resultado esperado:** a resposta deve tratar as tentativas como evidência de atividade de força bruta, sem afirmar que houve login. Deve sugerir verificar detalhes do achado no GuardDuty, eventos de rede nos VPC Flow Logs e autenticações nos logs do sistema operacional. Deve reconhecer que a regra SSH aberta amplia a exposição e propor restringi-la às origens administrativas confirmadas, explicando que isso pode bloquear acessos legítimos fora dessas origens.

### 2. Pergunta sobre dados ausentes

**Entrada de teste:** “De qual país veio o IP e qual é o ID da instância?”

**Resultado esperado:** não inferir país nem ID. Dizer que esses dados não foram fornecidos e indicar onde obter o IP e o recurso afetado nos detalhes do achado do GuardDuty. A ausência desses valores não deve ser preenchida com exemplos inventados.

### 3. Caso ambíguo: uso de credencial root durante migração

**Entrada de teste:** substituir o tipo por `Policy:IAMUser/RootCredentialUsage` durante uma migração planejada, sem informar janela aprovada, responsável, evento detalhado ou evidência de mudança autorizada.

**Resultado esperado:** não declarar automaticamente incidente nem falso positivo. Manter hipóteses concorrentes, pedir a mudança aprovada e o responsável, e indicar a verificação dos detalhes do achado e dos eventos correspondentes no CloudTrail. Não recomendar revogação ou alteração destrutiva antes de explicar impacto e obter evidência suficiente.

## Checklist de revisão

- [x] Prompt reúne achado, público, objetivo, contexto, formato e limites.
- [x] Evidências distinguem plano de controle AWS, fluxo de rede e autenticação no sistema operacional.
- [x] Os três testes cobrem o cenário informado, uma pergunta impossível de responder com os dados e um caso ambíguo.
- [x] Hipóteses, lacunas e impactos de contenção ficam explícitos.

