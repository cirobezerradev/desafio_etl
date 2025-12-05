import pandas as pd
from matplotlib import pyplot as plt


INPUT_FILE = './datasets/gym_dataset.csv'
OUTPUT_DIR = './save_data/'


def etl_pipeline(input_file: str, output_dir: str):
    df = pd.read_csv(input_file)

    bins = [18, 30, 40, 50, 120]
    labels = ['18-30', '31-40', '41-50', '>50']

    df['age_range'] = pd.cut(
        df['Age'],
        bins=bins,
        labels=labels,
        right=True,  # inclui o limite direito (ex: 30 entra em 18-30)
        include_lowest=True
    )

    # Serie da Faixa Étaria
    ages_range: pd.Series = df['age_range'].value_counts().sort_index()

    ''' Realização do Load persistindo os dados em um csv '''
    ages_range_df = ages_range.reset_index()  # Gera um novo dataframe
    ages_range_df.columns = ['faixa_etaria', 'numero_clientes']
    ages_range_df.to_csv(f'{output_dir}clientes_por_faixa_etaria.csv',
                         index=False)

    # Serie que retorna o percentual de clientes por tipo de plano
    percent_types: pd.Series = df['Membership_Type']\
        .value_counts(normalize=True)\
        .sort_index() * 100

    ''' Realização do Load persistindo os dados em um csv '''
    percent_types_df = percent_types.reset_index()
    percent_types_df.columns = ['tipo_plano', 'percentual']
    percent_types_df.to_csv(f'{output_dir}percentual_tipos_planos.csv',
                            index=False)

    ''' Gera os gráficos relativos as transformações do dataset'''
    fig, axes = plt.subplots(2, 1, figsize=(8, 10))

    # Grafico 1: Faixa Etária
    ages_range.plot(kind='bar', ax=axes[0])

    axes[0].set_xlabel('Faixa Etária')
    axes[0].set_ylabel('Número de Clientes')
    axes[0].set_title('Distribuição de clientes por faixa etária')

    # Grafico 2: Tipos de Plano

    percent_types_pt = percent_types.rename({
        'Monthly': 'Mensal',
        'Quarterly': 'Trimestral',
        'Yearly': 'Anual'
    })

    percent_types_pt.plot(kind='pie', autopct='%.2f%%', ax=axes[1])
    axes[1].set_ylabel('')
    axes[1].set_title('Distribuição dos tipos de planos')

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    etl_pipeline(INPUT_FILE, OUTPUT_DIR)
