document.addEventListener('DOMContentLoaded', function() {
    const filterLinks = document.querySelectorAll('.filter-link');
    
    filterLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            
            const type = this.dataset.type;
            const url = new URL(window.location.href);
            
            if (type) {
                url.searchParams.set('type', type);
            } else {
                url.searchParams.delete('type');
            }
            
            url.pathname = '/catalog/'; 
            
            window.location.href = url.toString();
        });
    });
});