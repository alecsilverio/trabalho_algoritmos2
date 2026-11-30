arquivo_clientes = open("clientes.txt", "w")
arquivo_clientes.write("Cod_Cli;Nome;Endereco;Fone\n")
arquivo_clientes.close()

arquivo_recebimentos = open("recebimentos.txt", "w")
arquivo_recebimentos.write("Num_doc;Valor_doc;Data_Emissao;Data_Vencimento;Cod_Cli\n")
arquivo_recebimentos.close()

print("Arquivos criados com sucesso.")