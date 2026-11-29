
const botao = document.getElementById("btnSaibaMais");
const mensagem = document.getElementById("mensagem");

botao.addEventListener("click", function () {
    mensagem.textContent =
        "Meu projeto utiliza GitHub Actions para automatizar o CI/CD!";
});
