# -*- mode: ruby -*-
# vi: set ft=ruby :

# RCI, 2025. Docente: joaojdacosta@gmail.com
# RCI, 2025. Aluno: 20211185@isptec.co.ao

Vagrant.configure("2") do |config| 
  # config.vm.box = "ktr/mininet"
  config.ssh.insert_key = false
  config.vbguest.auto_update = false
  config.vm.define "servidor" do |web_config|
    web_config.vm.box = "ubuntu/trusty64"
    web_config.vm.hostname = "MyServer"
    web_config.vm.network "private_network", ip: "192.11.85.21"
    web_config.vm.network "forwarded_port", guest: 70, host:7070
    web_config.vm.provider "virtualbox" do |vb|
      vb.name = "servidor"
      opts = ["modifyvm", :id, "--natdnshostresolver1", "on"]
      vb.customize opts
      vb.memory = "256"
    end # do vb
    web_config.vm.provision "shell", path: "bootstrap_web.sh"
  end # do web_config
  config.vm.define "cliente" do |web_config|
    web_config.vm.box = "ubuntu/trusty64"
    web_config.vm.hostname = "MyClient"
    web_config.vm.network "private_network", ip: "192.11.85.11"
    web_config.vm.provider "virtualbox" do |vb|
      vb.name = "cliente"
      opts = ["modifyvm", :id, "--natdnshostresolver1", "on"]
      vb.customize opts
      vb.memory = "256"
    end # do vb
  end # do web_config
end # do config
