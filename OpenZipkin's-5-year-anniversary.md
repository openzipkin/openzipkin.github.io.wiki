* This is not yet complete *

Today, March 16, 2020, we celebrate 5 years since [Eirik Sletteberg](https://github.com/eirslett) clicked send on the pivotal [Moving Zipkin out in the open](https://groups.google.com/d/msg/zipkin-dev/hug_bWIqdLY/gli4Qe1RrQAJ) email. This is a special notice with some recent wins in the ecosystem that happened in the last month. However, it is worthwhile mentioning why this email was special.

## Why was this email important?

Eirik and [Mick](https://github.com/michaelsembwever) worked on Zipkin at Finn.no at the time. They had responsibility to run their Zipkin site, but were dependent on Twitter to improve Zipkin. Zipkin was still managed by Twitter at the time, and their needs were different than the external community. For example, when Twitter switched internally from Cassandra onto a non-open source alternative, it resulted in neglect in the Cassandra component. This was a dilemma for those who had no access to the alternative, and desired to run Cassandra!

There were other differences in priority client side as well. For example, Twitter was originally a ruby on rails application and so its first tracing library was Ruby. When they moved to [Finagle](https://github.com/twitter/finagle) (Scala), the Ruby tracer became neglected (this was later recreated as [zipkin-ruby](https://github.com/openzipkin/zipkin-ruby)). Even sites that ran Finagle had other libraries to trace. Hence, two years before Eirik's email, [Kristof](https://github.com/kristofa) invented a Java tracing library [Brave](https://github.com/openzipkin/brave), still used today.

Differences continued into how projects run. For example, Twitter was operating largely as a mono repo and it was typical to build distributions from source (to deploy to Mesos at the time). However, external deployments were typically package in nature, or Docker. Site owners would need to individually build this Scala project from source, usually with some modifications, to ultimately turn it into something they could deploy.

These forces led to Eirik's email, and the culture of OpenZipkin that remains today. Sites owners want not just problems solved, but ownership to solve them. After some months of deliberation, Twitter decided to [get behind the community](https://groups.google.com/d/msg/zipkin-dev/fbOgEZpuQx4/QpQmCks_UoUJ). This resulted in effort on their part for both the external and internal migrations. For example, it required a major change to switch from a push to a pull model for Zipkin code deployments internally. In short, while getting behind the community was the right decision to make, Twitter doing that was not free, and they deserve a large deal of thanks for the efforts in doing so.

## What did OpenZipkin result in?
The "Moving Zipkin out in the open" email transformed into a new GitHub org [OpenZipkin](https://github.com/openzipkin). OpenZipkin committers are from different companies, usually volunteers who were at one point running a Zipkin site. No committer has more rights than another in OpenZipkin, and no company has more than two committers either. Committers routinely move in and out of focus as they switch roles or jobs, but the community itself behaves the same.

For the last 5 years, OpenZipkin transformed the server experience: dockerized the build, rewrote the server and the UI, and created the most widely supported tracing format [Zipkin v2](https://github.com/openzipkin/zipkin-api/blob/master/zipkin2-api.yaml). OpenZipkin supported existing tracing libraries and designed completely fresh ones such as [zipkin-go](https://github.com/openzipkin/zipkin-go) and [zipkin-php](https://github.com/openzipkin/zipkin-php). Volunteers built a new [website](https://zipkin.io/) adorned with a snazzy new logo.

The core Zipkin team held workshops and pow-wows, in some cases leading and other cases following other end users. We transformed our support model from google groups and 7 accounts on IRC in 2015 to an online community of over 2000 on [Gitter](https://gitter.im/openzipkin/zipkin). Volunteers continue to run, support and mentor each other: the site-centric spirit is as real today as when it started 5 years ago.

## What's new this year

### New Committer

### New Site docs

### New UI

TODO: short description and link to switching to lens as still most don't know this happened!

### Project Updates

TODO: links to last release notes with one-line summary