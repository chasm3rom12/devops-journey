data "yandex_compute_image" "ubuntu_image" {
	family = "ubuntu-2404-lts"
}

resource "yandex_compute_instance" "vm-1" {
	name		= "terraform-vm"
	platform_id	= "standard-v3"
	zone		= "ru-central1-a"

	resources {
		cores	= 2
		memory	= 2
	}

	boot_disk {
		initialize_params {
			image_id = data.yandex_compute_image.ubuntu_image.id
		}
	}

	network_interface {
		subnet_id	= yandex_vpc_subnet.main_subnet.id
		nat		= true
	}

	metadata = {
		# Мой публичный SSH-ключ, чтобы зайти на ВМ
		ssh-keys = "ubuntu:${file("~/.ssh/id_ed25519.pub")}"
	}
}
