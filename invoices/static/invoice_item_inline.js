// invoice_item_inline.js
document.addEventListener('DOMContentLoaded', function() {
    function updateTotalAmount() {
        $('.field-quantity').each(function() {
            var $row = $(this).closest('.form-row');
            var quantity = parseInt($(this).find('input').val());
            var price = parseFloat($row.find('.field-item .related-widget-wrapper-link').data('price'));
            var totalAmount = quantity * price;
            console.log("totalAmount",totalAmount)
            $row.find('.field-item_total_amount').text(totalAmount.toFixed(2));
        });
    }

    // Update total amount when quantity is changed
    $('.field-quantity input').on('input', updateTotalAmount);
});
