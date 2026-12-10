import pprint

networks = {}

with open('network.cfg','r') as fobj:
  for var in fobj.readlines():
    var = var.strip() 
    K,V = var.split('=')
    networks[K] = V

pprint.pprint(networks)

# update
networks['onboot'] = 'true'
networks['bootproto'] = 'static'
# add
networks['IPADDR'] = '10.20.30.40'
networks['PREFIX'] = 24
networks['DOMAIN'] = 'example.com'
networks['DNS1'] = '122.344.55.55'
networks['DNS2'] = '333.444.23.44'

print('') 
pprint.pprint(networks) 