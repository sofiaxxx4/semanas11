#REGISTRO DA SEMANA 11
#Feature Flags
habilitar_cupom_desconto = False
habilitar_pagamento_pix  = False


def renderizar_tela_de_pagamento():

    #Cmapo de cupom
    if habilitar_cupom_desconto:
         print("Mostrar campo: Cumpo de Desconto")


    # Forma de pagamento
    if habilitar_pagamento_pix:
        print("Mostrar botão: pagar com PIX")
    else:
        print("Mostrar botão: pagar com cartão")

renderizar_tela_de_pagamento()
