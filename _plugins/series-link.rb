#!/usr/bin/env ruby
#
# 모든 글을 시리즈에 연결한다. 카테고리 메뉴, 전체 글의 [시리즈명], 글 위의 시리즈 박스가 이 값을 쓴다.
# - 머리말에 series가 없으면: 마지막 카테고리와 제목이 같은 시리즈 → 카테고리가 똑같은 가장 최근 글의 시리즈 → '기타 글' 순서로 정한다.
# - series_title은 _data/series.yml의 제목을 쓴다(시리즈 이름을 한 곳에서만 바꾸면 됨).
# - 본문에 시리즈 박스가 없으면 맨 앞에 넣는다.

SERIES_BOX = '{% include series-nav.html %}'

Jekyll::Hooks.register :site, :post_read do |site|
  posts = site.posts.docs.sort_by(&:date).reverse
  given = posts.reject { |p| p.data['series'].to_s.empty? }
  titles = (site.data['series'] || []).to_h { |s| [s['key'], s['title']] }

  (posts - given).each do |post|
    cats = post.data['categories']
    named = titles.key(cats.last)
    same = given.find { |p| !cats.empty? && p.data['categories'] == cats }
    post.data['series'] = named || (same ? same.data['series'] : 'etc')
    post.data['series_title'] = same ? same.data['series_title'] : '기타 글'
    Jekyll.logger.info 'Series:', "#{post.relative_path} -> #{post.data['series']}"
  end

  posts.each do |post|
    key = post.data['series']
    post.data['series_title'] = titles[key] || post.data['series_title'] || key
    post.content = "#{SERIES_BOX}\n\n#{post.content}" unless post.content.include?(SERIES_BOX)
  end
end
