# Laboratório de Segurança Digital — sinais de ransomware e keylogger

Projeto em Python criado para o desafio **“Simulando um Malware de Captura de Dados Simples em Python e Aprendendo a se Proteger”**, da DIO. A proposta é compreender os riscos e praticar uma resposta defensiva usando cenários fictícios.

## Minha escolha para este desafio

O enunciado permite implementar os exemplos completos **ou documentar os estudos e adaptar os códigos**. Escolhi a segunda opção: fiz uma simulação local de alertas para os cenários de ransomware e keylogger, sem capturar informações de uma pessoa ou afetar arquivos reais.

O sumário da aula inclui preparação do ambiente, ransomware, keylogger, envio/exportação de dados e proteção. A página autenticada apresenta o conteúdo principal em vídeo e não oferece transcrição textual visível; por isso, este projeto trabalha os conceitos e a defesa, sem afirmar que reproduz o código da aula.

## O que o programa demonstra

Ao iniciar `main.py`, escolha um cenário:

1. **Keylogger:** alertas fictícios sobre tentativa de observar entrada de texto, aplicativo não reconhecido e comunicação com destino desconhecido.
2. **Ransomware:** alertas fictícios sobre alterações rápidas em documentos, processo desconhecido e uma mensagem de resgate representada como evento.
3. **Comparação:** apresenta os dois casos e recomendações para cada um.

Os eventos são exemplos fixos no código. O programa explica que um alerta merece atenção, mas não prova sozinho que houve uma infecção.

## Limites de segurança

Este projeto **não** captura teclas, monitora outros programas, esconde processos, envia e-mails, acessa a rede, percorre pastas, criptografa ou altera arquivos. Não há dado real nem senha de exemplo. É uma simulação didática de análise de alertas, não um antivírus ou detector instalado no sistema.

## Como executar

Requisito: Python 3.9 ou mais recente. Não é necessário instalar bibliotecas adicionais.

```bash
python main.py
```

No Windows, se `python` não estiver no PATH:

```powershell
py main.py
```

Escolha `1`, `2` ou `3` no menu. Para ver outro cenário, rode o programa novamente.

## Conceitos que registrei

### Ransomware

Ransomware é uma ameaça que pode impedir o acesso a arquivos, muitas vezes por meio de criptografia, e pressionar a vítima com uma exigência de resgate. O impacto pode atingir a disponibilidade dos dados e a continuidade do trabalho. Neste laboratório, a atividade em massa e a mensagem de resgate aparecem apenas como eventos inventados: nenhum arquivo é aberto ou modificado.

### Keylogger

Um keylogger malicioso pode tentar registrar o que uma pessoa digita e expor informações como credenciais. Neste laboratório, a captura é representada somente por um alerta fictício; não existe leitura de teclado nem registro de texto digitado.

### Resposta defensiva

Quando surgir um alerta, vale preservar o contexto, evitar inserir senhas em aplicativos suspeitos e pedir ajuda ao suporte ou à equipe de segurança. Uma investigação deve considerar os registros disponíveis e não se apoiar em um sinal isolado.

## Medidas de prevenção

- Mantenha sistema operacional, navegador e aplicativos atualizados.
- Baixe programas apenas de fontes confiáveis e confira remetentes e links antes de abrir anexos.
- Use senhas únicas e autenticação multifator; não compartilhe códigos de autenticação.
- Mantenha backups separados e verifique se a restauração funciona.
- Use antivírus/EDR e firewall conforme a orientação da equipe responsável.
- Para estudar amostras reais, use um laboratório autorizado e isolado, com snapshots e sem dados pessoais ou rede de produção.
- Se algo parecer errado, pare e peça ajuda; não tente executar novamente o arquivo suspeito.

## Estrutura do repositório

```text
lab-captura-segura/
├── main.py
├── README.md
├── relatorio_final.md
└── .gitignore
```

## Aprendizado pessoal

O principal aprendizado foi que compreender uma ameaça também significa saber limitar o experimento. Os sinais ajudam a orientar perguntas e uma investigação, mas a proteção depende de boas práticas, backups e resposta cuidadosa. Optei por manter a demonstração transparente e segura para que outra pessoa consiga entender o raciocínio sem expor dados.

## Referências

- [Desafio da DIO](https://www.dio.me/projects/simulando-um-malware-de-captura-de-dados-simples-em-python-e-aprendendo-a-se-proteger)
- [Documentação oficial do Python](https://docs.python.org/3/)
- [Documentação da biblioteca Cryptography](https://cryptography.io/)
- [Documentação do smtplib](https://docs.python.org/3/library/smtplib.html)
- [Documentação do GitHub Markdown](https://docs.github.com/pt/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
