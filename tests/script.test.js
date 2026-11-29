
const fs = require("fs");
const path = require("path");
const vm = require("vm");

test("Deve exibir uma mensagem ao clicar no botão", () => {

    // Simula os elementos HTML
    const mensagem = { textContent: "" };
    let funcaoClique;

    const botao = {
        addEventListener: function(evento, callback) {
            if (evento === "click") {
                funcaoClique = callback;
            }
        }
    };

    // Simula a busca dos elementos pelo ID
    const document = {
        getElementById: function(id) {
            if (id === "btnSaibaMais") return botao;
            if (id === "mensagem") return mensagem;
            return null;
        }
    };

    // Lê o JavaScript original
    const script = fs.readFileSync(
        path.join(__dirname, "../site/script.js"),
        "utf8"
    );

    // Executa o script em um ambiente simulado
    vm.runInNewContext(script, { document });

    // Simula o clique
    funcaoClique();

    // Verifica o resultado
    expect(mensagem.textContent).toBe(
        "Meu projeto utiliza GitHub Actions para automatizar o CI/CD!"
    );
});
