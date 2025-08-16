# Minha Instalação do Ollama 

## Hardware Information
- **Hardware Model:** Lenovo Legion Slim 5 16IRH8  
- **Memory:** 16.0 GiB  
- **Processor:** 13th Gen Intel® Core™ i5-13420H × 12  
- **Graphics:** Intel® Graphics (RPL-P)  
- **Graphics 1:** NVIDIA GeForce RTX™ 3050 6GB Laptop GPU  
- **Disk Capacity:** 1.0 TB  

## Software Information
- **Firmware Version:** M2CN28WW  
- **OS Name:** Fedora Linux 42 (Workstation Edition)  
- **OS Type:** 64-bit  
- **GNOME Version:** 48  
- **Windowing System:** Wayland  
- **Kernel Version:** Linux 6.15.9-201.fc42.x86_64  

---

## Instalação do Ollama no Toolbox

### 1. Criar container [Toolbox](https://docs.fedoraproject.org/en-US/fedora-silverblue/toolbox/)
```bash
toolbox create
```

Após a conclusão, entre no container:
```bash
toolbox enter
```

### 2. Instalar [Ollama](https://github.com/ollama/ollama)
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Verifique se o Ollama foi instalado:
```bash
ollama --version
```

### 3. Possível erro
Se ocorrer o seguinte erro:
```bash
[tosta@toolbx ~]$ ollama
bash: /usr/bin/ollama: Arquivo ou diretório inexistente
```

### 4. Solução
Descubra onde o Ollama foi instalado no host:
```bash
which ollama
```

Provavelmente estará em `/usr/local/bin/ollama`.

No toolbox, crie um link simbólico:
```bash
sudo ln -s /usr/local/bin/ollama /usr/bin/ollama
```

### 5. Execução
```bash
ollama serve
```

### 6. Início rápido ([Modelos disponíveis](https://github.com/ollama/ollama?tab=readme-ov-file#model-library))
```bash
ollama run gemma3
```
