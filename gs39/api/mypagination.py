from rest_framework.pagination import LimitOffsetPagination

class MyLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 2
    limit_query_param = 'mylimit'
    max_limit = 6
    offset_query_param = 'myoffset'

    
 