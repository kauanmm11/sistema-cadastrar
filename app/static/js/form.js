
// LOGIN E CADASTRO

const login = document.getElementById('form_login');
const empresa = document.getElementById('form_empresa');

document.getElementById('mostrar_cadastro_empresa')?.addEventListener('click', function(e) {
    e.preventDefault();
    login.style.display = 'none';
    empresa.style.display = 'block';
});

document.getElementById('mostrar_login')?.addEventListener('click', function(e) {
    e.preventDefault();
    empresa.style.display = 'none';
    login.style.display = 'block';
});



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
