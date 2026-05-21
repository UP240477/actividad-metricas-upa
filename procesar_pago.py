def procesar_pago(metodo, monto, usuario):
    if metodo == "tarjeta":
        if monto > 5000:
            if usuario.verificado and usuario.tiene_credito:
                return cargar_tarjeta(usuario, monto)
            else:
                return rechazar("verificacion o credito faltante")
        else:
            return cargar_tarjeta(usuario, monto)
    elif metodo == "transferencia":
        if usuario.banco_aprobado:
            if monto < usuario.limite_diario:
                return procesar_transferencia(usuario, monto)
            else:
                return rechazar("limite excedido")
        else:
            return rechazar("banco no aprobado")
    elif metodo == "efectivo":
        return generar_voucher(usuario, monto)
    elif metodo == "criptomoneda":
        if usuario.wallet_verificada:
            return procesar_cripto(usuario, monto)
        else:
            return rechazar("wallet no verificada")
    else:
        return rechazar("metodo invalido")
