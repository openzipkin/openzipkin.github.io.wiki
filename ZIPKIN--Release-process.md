1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>

<span id="title-text"> ZIPKIN : Release process </span>
=======================================================

Created by <span class="author"> Zoltán Nagy</span>, last modified by <span class="editor"> Adrian Cole</span> on Oct 15, 2018

Status

<span class="aui-icon aui-icon-small aui-iconfont-info confluence-information-macro-icon"></span>
**Draft.** Starting at around <a href="https://mail-archives.apache.org/mod_mbox/zipkin-dev/201809.mbox/%3CCAJkxq-iyj8YaY3CMESNVZcqoGKD5U_1WLV5xJOHNf4iWqiojKQ%40mail.gmail.com%3E" class="external-link">this e-mail</a>, the `zipkin-dev` mailing list started to discuss what exactly Zipkin releases under ASF would look like. This is a complex topic, and this document is a whiteboard to capture it. This should then lead to a proposal, and a decision, the result of which might be captured here or somewhere else.

Pre-ASF
=======

The **decision** to release a new version was usually made by whichever core contributor felt ownership for the project in question. A majority of releases were initiated by <a href="https://cwiki.apache.org/confluence/display/~adriancole" class="confluence-userlink user-mention">Adrian Cole</a>. **Technologically** releases of the Zipkin server were triggered by anyone with commit rights pushing a tag `release-N.M.L` to a commit on the `master` branch. The automated release pipeline is described in detail in <a href="https://github.com/openzipkin/zipkin/blob/7fdd9e7538c096a4ebeb120a54ce20b6f647f3c9/RELEASE.md" class="external-link">RELEASE.md</a>. The built artifacts were uploaded to BinTray, Maven Central. **Docker** image builds were then manually triggered in a similar way, and were uploaded to Docker Hub. Most Zipkin projects were set up in a similar way – for this document, we'll assume full homogeneity. **Release cadence** was “whenever we feel like it”, sometimes multiple times a week.

-   [Pre-ASF](#Releaseprocess-Pre-ASF)
-   [Considerations for releasing under ASF](#Releaseprocess-ConsiderationsforreleasingunderASF)
    -   [Requirements / constraints from ASF](#Releaseprocess-Requirements/constraintsfromASF)
-   [Options](#Releaseprocess-Options)
    -   [A. Only formal releases](#Releaseprocess-A.Onlyformalreleases)
    -   [B. Only formal releases, with extra tooling to share dev builds](#Releaseprocess-B.Onlyformalreleases,withextratoolingtosharedevbuilds)
    -   [C. ???](#Releaseprocess-C.???)

Considerations for releasing under ASF
======================================

Requirements / constraints from ASF
-----------------------------------

These are constraints we have to work with, and can not change. Do note that this document is not necessarily correct. This part is subject to change as we learn more about the actual requirements set by ASF. The authoritative source are the <a href="https://incubator.apache.org/guides/releasemanagement.html" class="external-link">ASF Incubator Release Management</a> and <a href="https://www.apache.org/dev/#releases" class="external-link">ASF Software Product Releases</a> documents. Especially relevant to Zipkin, since it's using Maven for most builds, is <a href="https://www.apache.org/dev/publishing-maven-artifacts.html" class="external-link">Publishing Maven Artifacts</a>.

-   Formal releases are voted upon by (P)PMCs, and must satisfy a number of conditions (condition list not directly relevant for this discussion)
-   <span class="inline-comment-marker" data-ref="4fbbbeda-916e-4753-8217-c520c9bc1e2f">Formal release versions are published</span> under <a href="https://dist.apache.org/repos/dist/release/" class="uri" class="external-link">https://dist.apache.org/repos/dist/release/</a>
-   Nightly and other dev artifacts can be published under <a href="https://dist.apache.org/repos/dist/dev/" class="uri" class="external-link">https://dist.apache.org/repos/dist/dev/</a>
-   SNAPSHOT artifacts can be published under <a href="https://repository.apache.org/content/repositories/snapshots/" class="uri" class="external-link">https://repository.apache.org/content/repositories/snapshots/</a>
-   Requirements / constraints from Zipkin
-   <img src="assets/images/icons/emoticons/help_16.svg" title="(question)" alt="(question)" class="emoticon emoticon-question" /> <span class="inline-comment-marker" data-ref="ab42a069-66f7-4805-a272-89371418dd67">Display releases on Zipkin website</span>

These are preferences from Zipkin contributors, derived from an understanding of existing development practices and the specific needs and expectations of the Zipkin user community.

-   Keep release overhead as low as possible, while satisfying ASF requirements
-   <img src="assets/images/icons/emoticons/help_16.svg" title="(question)" alt="(question)" class="emoticon emoticon-question" /> <span class="inline-comment-marker" data-ref="449c16d8-ddbe-44e2-8015-ec1ff8080ffc">Do we want to synchronize releases</span> of the various Zipkin projects?

Options
=======

Release processes of other Apache projects with similar requirements we may learn from:

-   Tiles: <a href="https://tiles.apache.org/framework/dev/snapshots.html" class="uri" class="external-link">https://tiles.apache.org/framework/dev/snapshots.html</a>
-   [Releasing jclouds](https://cwiki.apache.org/confluence/display/JCLOUDS/Releasing+jclouds)
-   SkyWalking: <a href="https://github.com/apache/incubator-skywalking/blob/master/docs/en/guides/How-to-release.md" class="uri" class="external-link">https://github.com/apache/incubator-skywalking/blob/master/docs/en/guides/How-to-release.md</a>

A. Only formal releases
-----------------------

This is a bare-bones approach minimizing tooling investment. For simplicity, let's examine the release process of the main Zipkin server under this model.

On commits to `master`:

-   Passing CI test jobs on `master` upload SNAPSHOT artifacts to the shapshots ASF repo, just like they do now (except until now they lived on Sonatype). Artifact: `zipkin-server 2.11.6-SNAPSHOT`
-   No Docker images are built. It's possible to put in *some* tooling work to allow triggering the build of "snapshot" Docker images from specific JARs.

When tag `rc-2.11.6` is pushed:

-   Release notes are written and committed into the repo
-   CI builds an artifact with version `2.11.6`, and uploads it to the dev repo. This will be the final release artifact if the release vote passes.
-   This triggers an automated Docker build, creating an image labeled `2.11.6-rc`
-   Formal vote process takes place. If the vote fails, stop here. If the vote passes:
-   The `2.11.6` JAR is promoted to the release Maven repository. The previously built Docker image receives the label `2.11.6`. These can initially be done manually, and are great candidates to encapsulate in CI jobs (either started manually on Jenkins, or by pushing a tag `release-2.11.6` and utilizing Travis / Circle).
-   Release is announced on channels (to be documented before this process is finalized)

B. Only formal releases, with extra tooling to share dev builds
---------------------------------------------------------------

This allows more flexibility in distributing builds that are not official releases.

First: do everything from Option A <img src="assets/images/icons/emoticons/biggrin.svg" title="(big grin)" alt="(big grin)" class="emoticon emoticon-laugh" />

When tag `dev-$USER-$FEATURE` is pushed, with the current snapshot version being `2.11.7-SNAPSHOT`, where $USER wants to get a build to someone so they can try out $FEATURE, or verify a fix, or anything else along those lines:

-   CI uploads an artifact `2.11.7-$USER-$FEATURE` to the dev repository
-   This triggers an automated Docker build, creating an image labeled `dev-2.11.7-$USER-$FEATURE`.

These artifacts are temporary, and are automatically cleaned up after a month of being uploaded.

C. ???
------

<span class="inline-comment-marker" data-ref="647d9602-530c-42e0-99eb-92255431c7c2">Add any more ideas here</span>.

Comments:
---------

<table>
<colgroup>
<col width="100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><span id="comment-93324000"></span>
<p>incidentally this reminds me a little of the piece we wrote &quot;how change works&quot; <a href="https://zipkin.io/pages/community.html" class="uri" class="external-link">https://zipkin.io/pages/community.html</a></p>
<div class="smallfont" align="left" style="color: #666666; width: 98%; margin-bottom: 10px;">
<img src="assets/images/icons/contenttypes/comment_16.png" width="16" height="16" /> Posted by adriancole at Sep 17, 2018 23:42
</div></td>
</tr>
<tr class="even">
<td><span id="comment-95651063"></span>
<p>do we want to describe CI here or only release?</p>
<div class="smallfont" align="left" style="color: #666666; width: 98%; margin-bottom: 10px;">
<img src="assets/images/icons/contenttypes/comment_16.png" width="16" height="16" /> Posted by adriancole at Oct 15, 2018 02:34
</div></td>
</tr>
<tr class="odd">
<td><span id="comment-95653183"></span>
<p>What do you mean by CI in this context? My understanding is we keep the current systems (Travis, Circle), so the only CI-related change would be implementing whatever process we come up here in the existing automation.</p>
<div class="smallfont" align="left" style="color: #666666; width: 98%; margin-bottom: 10px;">
<img src="assets/images/icons/contenttypes/comment_16.png" width="16" height="16" /> Posted by abesto at Oct 28, 2018 19:55
</div></td>
</tr>
</tbody>
</table>

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
