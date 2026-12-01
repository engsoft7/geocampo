# Contribuindo com o GeoCampo

O GeoCampo é um projeto aberto construído sobre o QField. Relate problemas e sugira melhorias no [rastreador do GeoCampo](https://github.com/engsoft7/geocampo/issues). Para dúvidas sobre funcionalidades que também existem no QField original, consulte o [rastreador do QField](https://github.com/opengisch/QField/issues).

## Código e documentação

1. Faça um fork de [engsoft7/geocampo](https://github.com/engsoft7/geocampo) e crie uma branch para sua mudança.
2. Consulte [`doc/dev.md`](doc/dev.md) para preparar o ambiente de compilação.
3. Faça commits pequenos, com uma descrição clara do motivo da mudança.
4. Abra um pull request para a branch `main` deste repositório. Explique o comportamento esperado e inclua passos para reproduzir ou capturas de tela quando forem úteis.

Mudanças gerais do QField podem ser propostas primeiro ao projeto original. Mudanças específicas do GeoCampo — como identidade visual, configuração Android e traduções próprias — devem ser propostas aqui.

## Traduções

As traduções herdadas do QField ficam em `i18n/qfield_<idioma>.ts`. Textos específicos ou correções do GeoCampo ficam em `i18n/geocampo_<idioma>.ts`. Para atualizar a camada própria, consulte a seção **Traduções** do [`README.md`](README.md) e rode o script indicado após instalar o `lupdate` do Qt 6.
