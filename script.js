
const botao = document.getElementById("btnSaibaMais");
const mensagem = document.getElementById("mensagem");

botao.addEventListener("click", function () {
    mensagem.textContent =
        "Nosso projeto utiliza GitHub Actions para automatizar o CI/CD!";
});
