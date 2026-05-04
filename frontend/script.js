function alterarModo() {
  const modo = document.getElementById("modo").value;
  const cavaCard = document.getElementById("cavaCard");
  cavaCard.classList.toggle("hidden", modo !== "cava");
}

async function gerar() {

  const modo = document.getElementById("modo").value;

  const data = {
    modo,
    origem: document.getElementById("origem").value,
    endereco: document.getElementById("endereco").value,
    placa: document.getElementById("placa").value,
    data: document.getElementById("data").value,
    ctrs: document.getElementById("ctrs").value
      .split("\n")
      .filter(l => l.trim() !== "")
  };

  const response = await fetch("https://SEU-BACKEND.onrender.com/gerar", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });

  const blob = await response.blob();
  const url = URL.createObjectURL(blob);

  const a = document.createElement("a");
  a.href = url;
  a.download = "ctrs.pdf";
  a.click();
}
