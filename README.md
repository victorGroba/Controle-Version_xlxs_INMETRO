# Sistema de Controle de Versões de Planilhas

## Descrição  
Sistema para monitorar, versionar e auditar planilhas Excel na pasta técnica do laboratório.

## Funcionalidades  
- Monitoramento automático da pasta compartilhada  
- Versionamento automático das planilhas  
- Comparação detalhada entre versões  
- Interface web para consulta e auditoria  
- Autenticação de usuários com permissões  

## Tecnologias  
- Backend: Python + Flask  
- Banco de dados: PostgreSQL  
- Monitoramento: Python watchdog  
- Comparação: openpyxl + lógica customizada  
- Frontend: Bootstrap + Jinja2  

## Como rodar  
1. Instalar dependências: `pip install -r requirements.txt`  
2. Configurar banco de dados PostgreSQL  
3. Executar script monitoramento `monitor/monitor.py`  
4. Executar backend Flask `run.py`  
5. Acessar interface via navegador  

## Autor  
José Victor Groba
