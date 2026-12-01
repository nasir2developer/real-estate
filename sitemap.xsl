<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:s="http://www.sitemaps.org/schemas/sitemap/0.9">
<xsl:output method="html" encoding="UTF-8" indent="yes"/>
<xsl:template match="/">
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Sitemap | Abro Real Estate</title>
<style>
body{margin:0;padding:32px 20px;background:#F7F5EF;color:#30332F;font:16px/1.6 Inter,system-ui,sans-serif}
main{max-width:900px;margin:0 auto}h1{font:500 30px Georgia,serif;color:#244A3A;margin:0 0 6px}
p{color:#666B62;margin:0 0 22px}table{width:100%;border-collapse:collapse;background:#fff;border:1px solid rgba(36,74,58,.16);border-radius:14px;overflow:hidden}
th,td{text-align:left;padding:12px 16px;border-bottom:1px solid rgba(48,51,47,.1);font-size:15px}
th{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#666B62;background:rgba(36,74,58,.06)}
a{color:#244A3A}td:last-child{white-space:nowrap;color:#666B62}
</style></head><body><main>
<h1>Abro Real Estate sitemap</h1>
<xsl:choose>
<xsl:when test="s:sitemapindex">
<p>This index lists <xsl:value-of select="count(s:sitemapindex/s:sitemap)"/> sitemaps, one per section of the site.</p>
<table><tr><th>Sitemap</th><th>Last modified</th></tr>
<xsl:for-each select="s:sitemapindex/s:sitemap"><tr><td><a href="{s:loc}"><xsl:value-of select="s:loc"/></a></td><td><xsl:value-of select="s:lastmod"/></td></tr></xsl:for-each>
</table></xsl:when>
<xsl:otherwise>
<p>This sitemap lists <xsl:value-of select="count(s:urlset/s:url)"/> pages. <a href="/sitemap.xml">Back to the sitemap index</a></p>
<table><tr><th>Page</th><th>Last modified</th></tr>
<xsl:for-each select="s:urlset/s:url"><tr><td><a href="{s:loc}"><xsl:value-of select="s:loc"/></a></td><td><xsl:value-of select="s:lastmod"/></td></tr></xsl:for-each>
</table></xsl:otherwise>
</xsl:choose>
</main></body></html>
</xsl:template>
</xsl:stylesheet>
