
// LOGIN E CADASTRO
const cadastro = document.getElementById('form_cadastro');
const login = document.getElementById('form_login');

const btncadastro = document.getElementById('mostrar_cadastro');
const btnlogin = document.getElementById('mostrar_login');

if (btncadastro && btnlogin && cadastro && login) {

    btncadastro.addEventListener('click', function(event) {
        event.preventDefault();

        login.style.display = 'none';
        cadastro.style.display = 'block';
    });

    btnlogin.addEventListener('click', function(event) {
        event.preventDefault();

        cadastro.style.display = 'none';
        login.style.display = 'block';
    });
}


// PRODUTOS E CLIENTES
const produtos = document.getElementById('form_produto');
const clientes = document.getElementById('form_cliente');

const btnprodutos = document.getElementById('mostrar_produtos');
const btnclientes = document.getElementById('mostrar_clientes');

if (btnprodutos && btnclientes && produtos && clientes) {

    btnprodutos.addEventListener('click', function(event) {
        event.preventDefault();

        clientes.style.display = 'none';
        produtos.style.display = 'block';
    });

    btnclientes.addEventListener('click', function(event) {
        event.preventDefault();

        produtos.style.display = 'none';
        clientes.style.display = 'block';
    });
}
