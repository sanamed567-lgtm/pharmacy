document.addEventListener('DOMContentLoaded', function() {
   
                    
    const observer = new MutationObserver(function() {
        const searchInput = document.querySelector('.select2-search__field');
        if (searchInput) {
            console.log("Select2 search input found.");
            searchInput.addEventListener('keydown', function(event) {
                
                if (event.key === 'Enter') {
                    event.preventDefault();
                    var qfield = document.querySelectorAll(
                        '#invoiceitem_set-group > div > fieldset.module > table > tbody > tr:not(#invoiceitem_set-empty.form-row.empty-form):not(.add-row)'
                    )
                    
                    const quantityField = document.querySelector(`#id_invoiceitem_set-${qfield.length-1}-quantity`);
                    console.log("Focusing on quantity field.");
                    quantityField.focus();
                    quantityField.addEventListener('keydown', function(event) {
                        if (event.key === 'Enter') {
                            event.preventDefault();
                            var qfield = document.querySelectorAll(
                                        '#invoiceitem_set-group > div > fieldset.module > table > tbody > tr:not(#invoiceitem_set-empty.form-row.empty-form):not(.add-row)'
                                    )
                            const priceField = document.querySelector(`#id_invoiceitem_set-${qfield.length-1}-price`);
                            console.log("Focusing on price field.");
                            priceField.focus();
                            priceField.addEventListener('keydown', function(event) {
                                
                                if (event.key === 'Enter') {
                                    if (priceField.value == ''){
                                        event.preventDefault()
                                        return
                                    }
                                    var qfield = document.querySelectorAll(
                                        '#invoiceitem_set-group > div > fieldset.module > table > tbody > tr:not(#invoiceitem_set-empty.form-row.empty-form):not(.add-row)'
                                    )
                                    if(document.querySelector(`#id_invoiceitem_set-${qfield.length-1}-price`).value == ''){
                                        return
                                    }
                                    event.preventDefault();
                                    const addItemButton = document.querySelector('#invoiceitem_set-group > div > fieldset > table > tbody > tr.add-row a');
                        
                                    if (addItemButton) {
                                        console.log("Clicking 'Add another invoice item' button.");
                                        addItemButton.click(); 
                        
                                        // Use requestAnimationFrame for smoother interaction
                                        requestAnimationFrame(() => {
                                            var qfield = document.querySelectorAll(
                                                '#invoiceitem_set-group > div > fieldset.module > table > tbody > tr:not(#invoiceitem_set-empty.form-row.empty-form):not(.add-row)'
                                            )
                                            console.log(qfield)
                                            const newSearchField = document.querySelector(`#invoiceitem_set-${qfield.length-1} > td.field-item > div > span > span.selection > span`);
                        
                                            if (newSearchField) {
                                                console.log("Found new search field for the new row. Clicking to open Select2 dropdown.");
                                                newSearchField.click(); // Simulate a click to open Select2 dropdown
                        
                                                requestAnimationFrame(() => {
                                                    const newSearchInput = document.querySelector('.select2-search__field');
                                                    if (newSearchInput) {
                                                        console.log("Focusing on new Select2 search input.");
                                                        newSearchInput.focus();
                                                    } else {
                                                        console.error("New search input not found, attempting to open the Select2 dropdown programmatically.");
                        
                                                        const mouseEvent = new MouseEvent('mousedown', {
                                                            bubbles: true,
                                                            cancelable: true,
                                                            view: window
                                                        });
                                                        newSearchField.dispatchEvent(mouseEvent);
                                                    }
                                                });
                                            } else {
                                                console.error("New search field not found for the new row.");
                                            }
                                        });
                                    }
                                }
                            });
                        }
                    });
                }
            });
        }
    });

    observer.observe(document.body, { childList: true, subtree: true });
  
});
