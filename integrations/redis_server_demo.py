"""Run against a dedicated local/test Redis. Uses unique keys, expires data automatically."""
import os,secrets,time
from redis_cache import Cache,connect,rate_allow
def main():
    r=connect()
    tenant='audit:'+secrets.token_hex(8);other=tenant+':other'
    assert r.ping()
    version=r.info('server')['redis_version']
    c=Cache(r);c.set(tenant,'m','v1','i1','q',{'value':'ok'},ttl=1)
    assert c.get(tenant,'m','v1','i1','q')=={'value':'ok'}
    assert c.get(other,'m','v1','i1','q') is None
    assert rate_allow(r,tenant,2,3) and rate_allow(r,tenant,2,3) and not rate_allow(r,tenant,2,3)
    time.sleep(1.1);assert c.get(tenant,'m','v1','i1','q') is None
    print(f'REDIS SERVER PASS | version={version} | PING, TTL, tenant isolation, quota')
    r.close()
if __name__=='__main__':main()
