1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[Workshops](Workshops_93323491.html)</span>

<span id="title-text"> ZIPKIN : 2019-01-30 Zipkin PPMC Pow-wow </span>
======================================================================

Created by <span class="author"> Adrian Cole</span>, last modified on Feb 01, 2019

<span style="color: rgb(0,0,0);">Goal</span>
--------------------------------------------

The group formerly known as OpenZipkin are over 3 years old, and are now the PPMC of Apache Incubating Zipkin. A lot has happened since we formed, including changes to governance and tooling. Meanwhile, some of us have never met together. The goal of our pow-wow is to firstly socialize and reflect on the years we've been together. Secondarily, we can dig into long term topics such as "should we write a golang proxy?" or "how will we successfully releases in ASF?"

### <span style="color: rgb(102,102,102);">Date</span>

<span style="color: rgb(0,0,0);">30-31 Jan during working hours in CEST (UTC +1)</span>

This is intentionally just prior to Fosdem

### <span style="color: rgb(102,102,102);">Location</span>

A small town: <span style="color: rgb(34,34,34);">Amersfoort, Netherlands. </span><span style="color: rgb(34,34,34);">Details are sent offline</span>

### <span style="color: rgb(102,102,102);">Output</span>

<span style="color: rgb(0,0,0);">We will add notes at the bottom of this document including links to things discussed and any takeaways.</span>

<span style="color: rgb(0,0,0);">Attendees</span>
-------------------------------------------------

<span style="color: rgb(0,0,0);">This pow-wow is for PPMC and routine contributors (iotw future committers). It will not be remote friendly or strictly scheduled, though we may have some ad-hoc video calls.</span>

### <span style="color: rgb(102,102,102);">Attending on-site</span>

1.  Bas van Beek (conceiver and who chose the lovely place)

2.  Adrian Cole
3.  Lance Linder
4.  Zoltán Nagy 
5.  <span style="color: rgb(0,0,0);">Max people onsite are 5!</span>

<span style="color: rgb(0,0,0);">Homework</span>
------------------------------------------------

<span style="color: rgb(0,0,0);">None yet</span>

<span style="color: rgb(0,0,0);">Agenda</span>
----------------------------------------------

<span style="color: rgb(0,0,0);">If any segment is </span>**in bold**<span style="color: rgb(0,0,0);">, it will be firmly coordinated for remote folks. Other segments may be lax or completely open ended.</span>

### <span style="color: rgb(0,0,0);">Wednesday, Jan 30</span>

|                                                 |                                                                                                      |
|-------------------------------------------------|------------------------------------------------------------------------------------------------------|
| <span style="color: rgb(0,0,0);">morning</span> | <span style="color: rgb(0,0,0);">get to <span style="color: rgb(34,34,34);">Amersfoort</span></span> |
| afternoon                                       | work on ASF releases                                                                                 |
| <span style="color: rgb(0,0,0);">evening</span> | <span style="color: rgb(0,0,0);">Explore the town</span>                                             |

### <span style="color: rgb(0,0,0);">Thursday, Jan 31</span>

|                                                 |                                                             |
|-------------------------------------------------|-------------------------------------------------------------|
| <span style="color: rgb(0,0,0);">morning</span> | <span style="color: rgb(0,0,0);">work on ASF release</span> |
| afternoon                                       | explore VoltDB as an backend                                |
| <span style="color: rgb(0,0,0);">evening</span> | <span style="color: rgb(0,0,0);">enjoy the town </span>     |

### <span style="color: rgb(0,0,0);">Friday, Feb 1</span>

<table>
<tbody>
<tr class="odd">
<td><span style="color: rgb(0,0,0);">morning</span></td>
<td><span style="color: rgb(0,0,0);">spike on <span>VoltDB</span></span></td>
</tr>
<tr class="even">
<td><span style="color: rgb(0,0,0);"><span>afternoon</span><br />
</span></td>
<td><span style="color: rgb(0,0,0);"><span style="color: rgb(0,0,0);">spike on </span><span style="color: rgb(0,0,0);">VoltDB</span><br />
</span></td>
</tr>
<tr class="odd">
<td><span style="color: rgb(0,0,0);">after that</span></td>
<td><span style="color: rgb(0,0,0);">some go to fosdem</span></td>
</tr>
</tbody>
</table>

<span style="color: rgb(0,0,0);">
Outcomes</span>
---------------------------------

<span style="color: rgb(0,0,0);">We came together with an idea to perform an ASF release of brave-karaf and a stretch goal to explore VoltDB as a potential MySQL replacement and possibly a late sampling solution. Wednesday to Thursday was mostly dedicated to the release, learning that driving via Jenkins was a path of less resistance. We ended up with snapshots deployed and github integration integrated with <a href="https://builds.apache.org/blue/organizations/jenkins/incubator-zipkin-brave-karaf/activity" class="external-link">Jenkins</a> thanks to Zoltan. We are waiting on ASF INFRA for validation of some permissions as well authorizing githooks to remove some manual steps. Because we don't have permissions to upload the the maven repos we couldn't perform an official release.</span>

<span style="color: rgb(0,0,0);">On Thursday night, we dove into <a href="https://github.com/adriancole/zipkin-voltdb" class="external-link">zipkin-voltdb</a>, using SQL to implement basic queries needed for the Zipkin http api. Working on an experimental repo, we could see the ingest rates were substantial and that this could be a good fit for l<span style="color: rgb(0,0,0);">ate sampling as well. On Friday, Zoltan and Lance experimented with export tables to prove that we can push data directly from VoltDB to another place. This is a key part in late sampling, as once we decide to retain a trace, we'll need to move it somewhere else, such as an http call, elasticsearch or kafka message. The logic we need to implement late sampling is more complex than what we could easily do in SQL, so we also developed code to push java procedures into VoltDB. With these two pieces, we have the parts to implement late sampling, but we still need to window the data. Various options for implementing this were evaluated including using TTL logic, but none fit perfectly.</span></span>

<span style="color: rgb(0,0,0);">Notes</span>
---------------------------------------------

<span style="color: rgb(0,0,0);">Notes will run below here as the day progresses. Please don't write anything that shouldn't be publicly visible!</span>

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
