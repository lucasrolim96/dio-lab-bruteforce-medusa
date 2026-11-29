# Relatório final — laboratório de segurança digital

## Objetivo

O objetivo deste projeto foi estudar, de forma responsável, como ransomware e keyloggers podem afetar dados e pessoas, e registrar medidas que ajudam a prevenir e responder a esses riscos.

## Abordagem

O desafio permite documentar os estudos ou adaptar as soluções. Escolhi criar uma simulação defensiva em Python com eventos fictícios. O programa apresenta alertas relacionados a captura de entrada e alterações em massa de arquivos, e sugere próximos passos.

Não implementei captura real de teclado, ocultação, envio de dados por e-mail, criptografia de arquivos ou alteração de dados. Assim, o projeto pode ser analisado sem coletar informações pessoais nem modificar documentos.

## O que aprendi

Um keylogger pode colocar credenciais e informações privadas em risco. Um ransomware pode afetar o acesso a documentos e interromper atividades. Em ambos os casos, a prevenção e uma resposta organizada reduzem o impacto.

Também aprendi que alertas devem ser interpretados no contexto: um evento isolado não comprova um incidente. É importante preservar evidências e procurar o suporte responsável.

## Medidas que considero importantes

- manter os sistemas atualizados;
- usar senhas únicas e autenticação multifator;
- manter backups recuperáveis;
- verificar a origem de programas, links e anexos;
- usar antivírus/EDR e firewall conforme a política da organização;
- estudar amostras somente em ambiente isolado e autorizado.

## Como executar

Com Python 3 instalado, rode `python main.py` ou `py main.py` no Windows e escolha um dos cenários no menu. O projeto usa somente a biblioteca padrão do Python.

## Limitações

Este projeto é uma simulação de alertas; não é detector de malware e não substitui ferramentas de segurança ou análise profissional. O sumário da aula foi consultado, mas o vídeo não disponibilizava transcrição textual nesta página. Portanto, este relatório documenta uma adaptação dos conceitos, e não uma reprodução literal de cada demonstração.
