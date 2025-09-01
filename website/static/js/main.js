/**
 * Main JavaScript file for Green Energy website
 */

// Document ready function
jQuery(document).ready(function($) {
    'use strict';

    // Preloader
    $(window).on('load', function() {
        $("#preloader").fadeOut("slow");
    });

    // Back to top button
    $(window).on('scroll', function() {
        if ($(this).scrollTop() > 600) {
            $('.back-to-top').fadeIn('slow');
        } else {
            $('.back-to-top').fadeOut('slow');
        }
    });
    
    $('.back-to-top').on('click', function(e) {
        e.preventDefault();
        $('html, body').animate({scrollTop: 0}, 800);
        return false;
    });

    // Mobile menu toggle
    $('.navbar-toggler').on('click', function() {
        $(this).toggleClass('active');
    });

    // Smooth scrolling for anchor links
    $('a[href*="#"]:not([href="#"])').on('click', function() {
        if (location.pathname.replace(/^\//, '') === this.pathname.replace(/^\//, '') && 
            location.hostname === this.hostname) {
            
            var target = $(this.hash);
            target = target.length ? target : $('[name=' + this.hash.slice(1) + ']');
            
            if (target.length) {
                $('html, body').animate({
                    scrollTop: target.offset().top - 100
                }, 1000);
                return false;
            }
        }
    });

    // Sticky header on scroll
    $(window).on('scroll', function() {
        if ($(window).scrollTop() > 100) {
            $('.header-area').addClass('sticky');
        } else {
            $('.header-area').removeClass('sticky');
        }
    });

    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Contact form submission
    $('.contact-form').on('submit', function(e) {
        e.preventDefault();
        
        var $form = $(this);
        var $submitBtn = $form.find('button[type="submit"]');
        var $alert = $('.alert', $form);
        
        // Reset form state
        $alert.removeClass('alert-success alert-danger').hide();
        $('.is-invalid', $form).removeClass('is-invalid');
        $('.invalid-feedback', $form).remove();
        
        // Disable submit button
        $submitBtn.prop('disabled', true);
        
        // Show loading state
        $submitBtn.html('<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Sending...');
        
        // Submit form via AJAX
        $.ajax({
            url: $form.attr('action'),
            type: 'POST',
            data: $form.serialize(),
            dataType: 'json',
            success: function(response) {
                if (response.success) {
                    // Show success message
                    $alert.addClass('alert-success')
                          .html('<i class="fas fa-check-circle me-2"></i>' + response.message)
                          .fadeIn();
                    
                    // Reset form
                    $form.trigger('reset');
                    
                    // Scroll to success message
                    $('html, body').animate({
                        scrollTop: $alert.offset().top - 100
                    }, 500);
                } else {
                    // Show error message
                    $alert.addClass('alert-danger')
                          .html('<i class="fas fa-exclamation-circle me-2"></i>' + response.message)
                          .fadeIn();
                }
            },
            error: function(xhr) {
                var errors = xhr.responseJSON;
                var errorMessage = 'An error occurred. Please try again.';
                
                if (errors && errors.errors) {
                    // Handle form validation errors
                    $.each(errors.errors, function(field, messages) {
                        var $field = $('[name="' + field + '"]', $form);
                        var $errorContainer = $('<div class="invalid-feedback">' + messages[0] + '</div>');
                        
                        $field.addClass('is-invalid');
                        $field.after($errorContainer);
                    });
                    
                    errorMessage = 'Please correct the errors below.';
                }
                
                $alert.addClass('alert-danger')
                      .html('<i class="fas fa-exclamation-circle me-2"></i>' + errorMessage)
                      .fadeIn();
                
                // Scroll to first error
                var $firstError = $('.is-invalid').first();
                if ($firstError.length) {
                    $('html, body').animate({
                        scrollTop: $firstError.offset().top - 150
                    }, 500);
                }
            },
            complete: function() {
                // Re-enable submit button
                $submitBtn.prop('disabled', false).html('Send Message');
            }
        });
    });

    // Initialize AOS (Animate On Scroll) if available
    if (typeof AOS !== 'undefined') {
        AOS.init({
            duration: 800,
            easing: 'ease-in-out',
            once: true
        });
    }

    // Initialize counter up if available
    if ($.fn.counterUp) {
        $('.counter').counterUp({
            delay: 10,
            time: 1000
        });
    }
});
