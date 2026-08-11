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
    page_title="Transações | SYSFIN",
    page_icon="💳",
    layout="wide"
)


if "transacoes" not in st.session_state:
    st.session_state.transacoes = []


st.title("💳 Transações")

st.write(
    "Cadastre e visualize as movimentações "
    "financeiras do SYSFIN."
)


st.divider()


st.subheader("Nova transação")


with st.form("formulario_transacao"):
    data_transacao = st.date_input(
        "Data da transação"
    )

    descricao = st.text_input(
        "Descrição",
        placeholder="Exemplo: Supermercado"
    )

    categoria = st.selectbox(
        "Categoria",
        options=[
            "Alimentação",
            "Supermercado",
            "Delivery",
            "Transporte",
            "Combustível",
            "Moradia",
            "Saúde",
            "Educação",
            "Lazer",
            "Assinaturas",
            "Compras",
            "Contas",
            "Taxas e juros",
            "Outros"
        ]
    )

    tipo_transacao = st.selectbox(
        "Tipo da transação",
        options=[
            "Despesa",
            "Receita"
        ]
    )

    valor = st.number_input(
        "Valor da transação",
        min_value=0.0,
        value=0.0,
        step=10.0,
        format="%.2f"
    )

    botao_cadastrar = st.form_submit_button(
        "Cadastrar transação",
        type="primary"
    )


if botao_cadastrar:
    descricao_limpa = descricao.strip()

    if descricao_limpa == "":
        st.error(
            "Informe uma descrição para a transação."
        )

    elif valor <= 0:
        st.error(
            "O valor da transação deve ser maior que zero."
        )

    else:
        nova_transacao = {
            "data": data_transacao.strftime("%d/%m/%Y"),
            "descricao": descricao_limpa,
            "categoria": categoria,
            "tipo": tipo_transacao,
            "valor": valor
        }

        st.session_state.transacoes.append(
            nova_transacao
        )

        st.success(
            "Transação cadastrada com sucesso!"
        )


st.divider()


st.subheader("Transações cadastradas")


if len(st.session_state.transacoes) == 0:
    st.info(
        "Nenhuma transação foi cadastrada até o momento."
    )

else:
    total_receitas = 0.0
    total_despesas = 0.0

    for transacao in st.session_state.transacoes:
        if transacao["tipo"] == "Receita":
            total_receitas = (
                total_receitas + transacao["valor"]
            )

        elif transacao["tipo"] == "Despesa":
            total_despesas = (
                total_despesas + transacao["valor"]
            )

    saldo_atual = total_receitas - total_despesas

    quantidade_transacoes = len(
        st.session_state.transacoes
    )

    coluna_quantidade, coluna_receitas, coluna_despesas, coluna_saldo = (
        st.columns(4)
    )

    with coluna_quantidade:
        st.metric(
            label="Quantidade de transações",
            value=quantidade_transacoes
        )

    with coluna_receitas:
        st.metric(
            label="Total de receitas",
            value=formatar_moeda(total_receitas)
        )

    with coluna_despesas:
        st.metric(
            label="Total de despesas",
            value=formatar_moeda(total_despesas)
        )

    with coluna_saldo:
        st.metric(
            label="Saldo atual",
            value=formatar_moeda(saldo_atual)
        )

    transacoes_para_exibir = []

    for transacao in st.session_state.transacoes:
        transacao_formatada = {
            "Data": transacao["data"],
            "Descrição": transacao["descricao"],
            "Categoria": transacao["categoria"],
            "Tipo": transacao["tipo"],
            "Valor": formatar_moeda(
                transacao["valor"]
            )
        }

        transacoes_para_exibir.append(
            transacao_formatada
        )

    st.dataframe(
        transacoes_para_exibir,
        use_container_width=True,
        hide_index=True
    )

    if saldo_atual > 0:
        st.success(
            "O saldo atual está positivo em "
            f"{formatar_moeda(saldo_atual)}."
        )

    elif saldo_atual < 0:
        valor_negativo = abs(saldo_atual)

        st.error(
            "As despesas ultrapassam as receitas em "
            f"{formatar_moeda(valor_negativo)}."
        )

    else:
        st.info(
            "As receitas e as despesas possuem "
            "o mesmo valor."
        )

    if st.button(
        "Excluir todas as transações",
        type="secondary"
    ):
        st.session_state.transacoes = []

        st.rerun()