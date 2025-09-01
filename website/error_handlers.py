from django.shortcuts import render
from django.template import RequestContext
from django.template.loader import render_to_string
from django.http import HttpResponse, HttpResponseServerError, HttpResponseForbidden, HttpResponseBadRequest, HttpResponseNotFound

def bad_request(request, exception, template_name='website/400.html'):
    return HttpResponseBadRequest(render_to_string(template_name, {
        'exception': str(exception)
    }, request=request))

def permission_denied(request, exception, template_name='website/403.html'):
    return HttpResponseForbidden(render_to_string(template_name, {
        'exception': str(exception)
    }, request=request))

def page_not_found(request, exception, template_name='website/404.html'):
    return HttpResponseNotFound(render_to_string(template_name, {
        'exception': str(exception)
    }, request=request))

def server_error(request, template_name='website/500.html'):
    return HttpResponseServerError(render_to_string(template_name, {}, request=request))
