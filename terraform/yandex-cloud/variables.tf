variable "cloud_id" { type = string }
variable "folder_id" { type = string }

variable "vm_cores" {
	description	= "Количество ядер"
	type		= number
	default		= 2
}

variable "vm_memory" {
	description	= "Объем памяти в ГБ"
	type		= number
	default		= 2
}


