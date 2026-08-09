import streamlit as st

def formatar_moeda(valor):
    valor_formatado = f"{valor:,.2f}"

    valor_formatado = valor_formatado.replace(
        ",",
        "TEMPORARIO"
    )

    valor_formatado = valor_formatado.replace(
        ".",
        ","
    )

    valor_formatado = valor_formatado.replace(
        "TEMPORARIO",
        "."
    )

    return f"R$ {valor_formatado}"


st.set_page_config(
    page_title="SYSFIN",
    page_icon="💰",
    layout="wide"
)


st.title("💰 SYSFIN")
st.subheader("Sistema Financeiro Inteligente")

st.write(
    "Informe os dados do cartão para visualizar "
    "a situação financeira atual."
)


st.divider()


st.header("Dados do cartão")

nome_cartao = st.text_input(
    "Nome do cartão",
    value="Cartão principal"
)

limite_cartao = st.number_input(
    "Limite total do cartão",
    min_value=0.0,
    value=5000.0,
    step=100.0,
    format="%.2f"
)

fatura_atual = st.number_input(
    "Valor atual da fatura",
    min_value=0.0,
    value=3200.0,
    step=50.0,
    format="%.2f"
)


limite_disponivel = limite_cartao - fatura_atual

coluna_dias_1, coluna_dias_2 = st.columns(2)

with coluna_dias_1:
    dias_decorridos = st.number_input(
        "Dias decorridos desde o fechamento anterior",
        min_value=1,
        max_value=31,
        value=10,
        step=1
    )

with coluna_dias_2:
    dias_totais_periodo = st.number_input(
        "Total de dias do período da fatura",
        min_value=1,
        max_value=31,
        value=30,
        step=1
    )

if limite_cartao > 0:
    percentual_utilizado = (
        fatura_atual / limite_cartao
    ) * 100
else:
    percentual_utilizado = 0.0

if dias_decorridos > dias_totais_periodo:
    st.error(
        "🔴🔴🔴Os dias decorridos não podem ser maiores "
        "que o total de dias do período.🔴🔴🔴"
    )

    st.stop()

media_diaria = (fatura_atual / dias_decorridos)

projecao_fatura = (media_diaria * dias_totais_periodo)

st.divider()



st.header("Resumo financeiro")

coluna_1, coluna_2, coluna_3, coluna_4 = st.columns(4)

with coluna_1:
    st.metric(
        label="Limite do cartão",
        value=formatar_moeda(limite_cartao)
    )

with coluna_2:
    st.metric(
        label="Fatura atual",
        value=formatar_moeda(fatura_atual)
    )

with coluna_3:
    st.metric(
        label="Limite disponível",
        value=formatar_moeda(limite_disponivel)
    )

with coluna_4:
    st.metric(
        label="Limite utilizado",
        value=f"{percentual_utilizado:.1f}%"
    )


st.progress(
    min(percentual_utilizado / 100, 1.0)
)


if percentual_utilizado < 50:
    st.success(
        "Situação saudável: menos de 50% "
        "do limite foi utilizado."
    )
elif percentual_utilizado < 70:
    st.info(
        "Situação de acompanhamento: mais de 50% "
        "do limite já foi utilizado."
    )
elif percentual_utilizado < 85:
    st.warning(
        "Atenção: o uso do cartão já ultrapassou "
        "70% do limite."
    )
elif percentual_utilizado <= 100:
    st.error(
        "Risco elevado: mais de 85% do limite "
        "já foi utilizado."
    )
else:
    st.error(
        "Limite ultrapassado: a fatura atual está "
        "acima do limite cadastrado."
    )


st.divider()


st.subheader("Projeção de fechamento")

coluna_projecao_1, coluna_projecao_2 = st.columns(2)

with coluna_projecao_1:
    st.metric(
        label="Média diária de gastos",
        value=formatar_moeda(media_diaria)
    )

with coluna_projecao_2:
    st.metric(
        label="Projeção da fatura",
        value=formatar_moeda(projecao_fatura)
    )


if projecao_fatura > limite_cartao:
    diferenca_projetada = (
        projecao_fatura - limite_cartao
    )

    st.error(
        "Mantendo o ritmo atual, a fatura poderá "
        "ultrapassar o limite em "
        f"{formatar_moeda(diferenca_projetada)}.💸💸💸"
    )
else:
    limite_projetado_disponivel = (
        limite_cartao - projecao_fatura
    )

    st.success(
        "Mantendo o ritmo atual, a fatura deverá "
        "permanecer dentro do limite, com "
        f"{formatar_moeda(limite_projetado_disponivel)} "
        "disponíveis.💵💵💵"
    )


st.divider()

st.caption(f"Cartão analisado: {nome_cartao}")
st.caption("Versão atual do SYSFIN: 0.2.0")