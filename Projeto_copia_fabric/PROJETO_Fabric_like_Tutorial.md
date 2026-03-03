🚀 Projeto Lakehouse Estilo Microsoft FabricEste projeto demonstra como montar, em um ambiente local, uma arquitetura que emula o Lakehouse do Microsoft Fabric. O foco é a organização entre dados não gerenciados (Files) e dados gerenciados em tabelas transacionais (Tables usando Delta Lake).📋 Visão Geral do DesignNo Fabric, o Lakehouse Explorer organiza os dados em dois grandes baldes:Files: Área "não gerenciada" (Bronze/Raw). Suporta qualquer formato (Excel, CSV, JSON, XML, Parquet, Imagens).Tables: Área "gerenciada" (Silver/Gold). As tabelas são obrigatoriamente no formato Delta (Parquet + log de transações _delta_log).🛠️ 0) Pré-requisitosPython: 3.10 ou 3.11.VS Code: Extensão Python e Jupyter instaladas.Ambiente Virtual: Recomendado (venv).📂 1) Estrutura de PastasCrie a estrutura abaixo para refletir fielmente o ambiente do Fabric:Plaintextseu_projeto/
├─ lakehouse/
│  ├─ Files/          # Área não gerenciada (Landing/Raw)
│  │  ├─ landing/
│  │  └─ raw/
│  └─ Tables/         # Área gerenciada (Tabelas Delta)
│     └─ dbo/
├─ notebooks/         # Experimentos e ETLs
└─ src/               # Scripts de automação (Fabric-like)
Comandos de CriaçãoSOComandoPowerShellmkdir -Force .\lakehouse\Files\landing, .\lakehouse\Files\raw, .\lakehouse\Tables\dbo, .\notebooks, .\src\fabric_likeBash/Linuxmkdir -p ./lakehouse/Files/landing ./lakehouse/Files/raw ./lakehouse/Tables/dbo ./notebooks ./src/fabric_like📦 2) Instalação de DependênciasExecute no terminal para garantir suporte a todos os formatos de I/O do Pandas:Bashpip install --upgrade pip setuptools wheel
pip install pandas openpyxl pyarrow lxml deltalake
# Opcionais para formatos específicos
pip install pyxlsb odfpy fastparquet

📥 3) Ingestão: Colocando arquivos em FilesMova seus arquivos para lakehouse/Files/raw/. O sistema está pronto para ler:Book.xlsx (Excel)dados.csv (CSV)dados.json (JSON)dados.xml (XML)dados.parquet (Parquet)🧪 4) Leitura de Dados (Notebook)No diretório notebooks/, utilize o os.path para navegar entre as pastas:Exemplos Rápidos:Pythonimport pandas as pd
import os

# Exemplo Excel
path = os.path.join("..", "lakehouse", "Files", "raw", "Book.xlsx")
df = pd.read_excel(path)

# Exemplo XML
path_xml = os.path.join("..", "lakehouse", "Files", "raw", "dados.xml")
df_xml = pd.read_xml(path_xml)

💎 5) Conversão para Delta (Área Tables)Esta é a etapa que transforma arquivos comuns em tabelas do Lakehouse.Via deltalake (Leve e Rápido)Pythonfrom deltalake import write_deltalake
import os

table_dir = os.path.join("..", "lakehouse", "Tables", "dbo", "Book")
write_deltalake(table_dir, df, mode="overwrite")
Via PySpark (Escalabilidade Fabric)Python# Configuração para habilitar o suporte Delta no Spark local
sdf.write.format("delta").mode("overwrite").save(table_dir)

⚙️ 6) Script de BootstrapO arquivo src/fabric_like/bootstrap_lakehouse.py automatiza a criação do ambiente inicial, gerando dados de semente e convertendo-os automaticamente para Delta, priorizando o Spark se estiver disponível.Para rodar:Bashpython ./src/fabric_like/bootstrap_lakehouse.py

🔍 7) Resumo de CompatibilidadeFormatoBiblioteca NecessáriaUso no FabricExcelopenpyxl / pyxlsbSuportado em FilesCSV/JSONNativo (Pandas)Comum em Landing ZonesXMLlxmlSuportado via Pandas/SparkDeltadeltalake / pysparkPadrão Ouro em Tables⚠️ Problemas ComunsCaminhos Relativos: Certifique-se de que o Notebook está rodando com o diretório de trabalho correto (os.getcwd()).Engines Faltantes: Se o erro for ImportError, verifique se instalou openpyxl (Excel) ou pyarrow (Parquet).