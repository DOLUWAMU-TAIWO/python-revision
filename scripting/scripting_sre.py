#with open ('/Users/modocentral/PycharmProjects/Revision/Zen-price-data.csv', 'r') as f:
    #for line in f:

default ="/Users/modocentral/PycharmProjects/Revision/"



def write_to_file(str,default,filename):
    with open (default + filename, 'a') as f:
        f.write(str)

write_to_file("dolu","/Users/modocentral/PycharmProjects/Revision/","zen-result")