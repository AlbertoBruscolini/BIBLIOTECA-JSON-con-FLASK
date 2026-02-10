document.addEventListener('DOMContentLoaded', function(){
  const form = document.getElementById('bookForm');
  if(!form) return;

  form.addEventListener('submit', function(e){
    const title = document.getElementById('title').value.trim();
    const author = document.getElementById('author').value.trim();
    const year = document.getElementById('year').value.trim();

    let errors = [];
    if(!title) errors.push('Titolo richiesto');
    if(!author) errors.push('Autore richiesto');
    if(year && isNaN(Number(year))) errors.push('Anno non valido');

    if(errors.length){
      e.preventDefault();
      alert(errors.join('\n'));
    }
  });
});
