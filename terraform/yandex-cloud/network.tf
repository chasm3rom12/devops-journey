data "yandex_vpc_network" "default" {
	network_id = "enp0qfudqb14lukmlc2f"
}

resource "yandex_vpc_subnet" "main_subnet" {
	name		= "devops_subnet"
	zone		= "ru-central1-a"
	network_id	= data.yandex_vpc_network.default.id
	v4_cidr_blocks	= ["10.0.1.0/24"]
}

