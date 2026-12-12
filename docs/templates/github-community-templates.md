# GitHub community templates for education

These working examples illustrate how a school, department, teaching community, or educational project can make GitHub contributions easier for students and faculty. They are not an institutional policy, learning management system (LMS), or substitute for approved academic support. Adopt only the forms that fit the repository and the people using it.

## Choose the appropriate channel

| Need | Channel | Audience |
| --- | --- | --- |
| Report a fault in shared code or tooling | Issue | Students, faculty, maintainers |
| Report an installation or setup obstacle | Issue | Students and faculty |
| Report unclear or inaccurate instructions | Issue | All contributors |
| Report a barrier to access | Issue or approved private accessibility route | All users |
| Suggest a new capability | Issue | All contributors |
| Improve the instructional value of a resource | Issue | Students and faculty |
| Ask a general computing question | Discussion: Q&A | Learners and mentors |
| Exchange instructional approaches | Discussion: Teaching practices | Faculty and other educators |
| Share authorized projects and lessons learned | Discussion: Show and tell | Students and faculty |
| Propose file changes | Pull request (PR) | Authorized contributors |
| Report a suspected vulnerability | Private vulnerability reporting | All users |
| Ask about grades, personal coursework, or accommodations | Approved private institutional or course channel | Students and faculty |

Use an issue for a trackable problem or proposed improvement, a discussion for conversation, and a PR for reviewing a proposed change to files. Do not require students to publish assessed work or use a public channel for confidential assistance.

## Directory guides

- [Issue forms](community/issues.md)
- [Discussion category forms](community/discussions.md)
- [Pull request templates](community/pull-requests.md)

The guides are stored outside active GitHub template directories so documentation is not accidentally interpreted as a selectable template body.

## Issue forms

The [issue templates directory](../../.github/ISSUE_TEMPLATE) contains YAML forms that can be deployed as defaults. These examples use small required field sets, optional technical context, and no preassigned labels, teams, or project metadata. The existing issue chooser permits blank issues so unexpected requests are not excluded; an adopting organization can change that choice after considering accessibility and support alternatives.

| File | Purpose |
| --- | --- |
| [accessibility.yml](../../.github/ISSUE_TEMPLATE/accessibility.yml) | Describe an accessibility barrier without requiring diagnosis or technical expertise. |
| [bug_report.yml](../../.github/ISSUE_TEMPLATE/bug_report.yml) | Report a fault in project behavior. |
| [documentation.yml](../../.github/ISSUE_TEMPLATE/documentation.yml) | Report a documentation problem. |
| [feature_request.yml](../../.github/ISSUE_TEMPLATE/feature_request.yml) | Propose a new or improved capability. |
| [setup_blocker.yml](../../.github/ISSUE_TEMPLATE/setup_blocker.yml) | Report difficulty preparing a development environment. |
| [learning_resource_feedback.yml](../../.github/ISSUE_TEMPLATE/learning_resource_feedback.yml) | Improve learning resources using constructive feedback. |
| [config.yml](../../.github/ISSUE_TEMPLATE/config.yml) | Offer alternate support routes and control blank issues. |

A receiving repository with its own valid issue form or issue configuration does not receive the default issue-template directory. Provide the complete desired set when creating a local override. Templates do not create labels; configure any labels you decide to introduce in the default and receiving repositories.

## Discussion category forms

Enable Discussions in the intended repository and create categories with the desired names and formats. Forms match category slugs, not display names or filenames chosen arbitrarily. Verify the actual slug in the category URL, and rename a form if needed. The examples do not create categories, enable Discussions, or set audience permissions.

| File | Suggested category | Format |
| --- | --- | --- |
| [q-and-a.yml](../../.github/DISCUSSION_TEMPLATE/q-and-a.yml) | Q&A (slug `q-and-a`) | Question and answer |
| [teaching-practices.yml](../../.github/DISCUSSION_TEMPLATE/teaching-practices.yml) | Teaching practices | Open-ended discussion |
| [show-and-tell.yml](../../.github/DISCUSSION_TEMPLATE/show-and-tell.yml) | Show and tell | Open-ended discussion |

Use the teaching category for peer exchange, not private faculty deliberations. If access needs to be limited to faculty, use a suitably restricted repository or approved institutional platform. A category name is not an access control. Do not use GitHub Discussions as the only way to obtain required course support. Poll categories do not use these forms.

## Pull request templates

Retain the [automatic general PR template](../../.github/PULL_REQUEST_TEMPLATE.md) for routine changes. The named templates below illustrate audience- and task-specific review practices. Select a named template explicitly by adding `template=filename.md` to a supported GitHub compare or new-PR URL (use `&` if a query string already exists). For dependable selection, copy named templates to `.github/PULL_REQUEST_TEMPLATE/` in the receiving repository and test the entry links. Naming a file `default.md` inside that folder does not make it the automatic template.

| File | Use |
| --- | --- |
| [student-contribution.md](../../.github/PULL_REQUEST_TEMPLATE/student-contribution.md) | Student contributions authorized by the repository or course. |
| [educational-resource.md](../../.github/PULL_REQUEST_TEMPLATE/educational-resource.md) | Faculty or instructional content changes. |
| [feedback.md](../../.github/PULL_REQUEST_TEMPLATE/feedback.md) | A proposed revision arising from feedback. |

Do not require students to approve or merge their own changes. A PR template is a review aid, not an assessment rubric or enforcement mechanism. Establish appropriate review responsibilities and branch rules separately.

## Private vulnerability reporting

The [vulnerability report form](../../.github/VULNERABILITY_REPORT.yml) complements the [security policy](../../SECURITY.md). Enable private vulnerability reporting in each applicable repository and verify the reporting path. Do not turn a public issue template into a security incident form. Direct institutional incidents to authorized institutional channels.

## Adoption checklist

1. Decide which resources, audiences, and types of contributions are in scope. Determine who will maintain and moderate the channels.
2. Confirm that you have permission to reuse the templates and preserve attribution and license conditions. See the [licensing standard](../standards/licensing.md).
3. Place selected defaults in the appropriate organization `.github` repository. Use the applicable visibility for the account type. For course-specific differences, place the required files directly in the course repository or its starter template.
4. Replace the personal account's policy URLs and contact links with verified links to your own support, accessibility, and security resources. Retain an accessible private alternative. Confirm the destination pages are available to intended users.
5. Choose suitable visibility, permissions, moderation, and notification settings. Avoid requesting grades, student identifiers, private communications, diagnoses, or unrestricted logs in any public form.
6. If introducing automatic labels, assignments, or routing automation, configure them explicitly and test each receiving repository. Keep required fields limited to information needed to begin triage.
7. Test in a sandbox repository as both a maintainer and an ordinary contributor. Check issue chooser visibility, category slugs, PR selection, private reporting, keyboard access, required fields, and local overrides. Review output before wider deployment.
8. Publish instructions for students and faculty on where to ask questions, report problems, propose changes, and get private help. Review the forms periodically with the people who use them.

GitHub can display eligible default community files without copying them into receiving repositories. A student-owned copy does not automatically inherit institutional defaults. Workflows, licenses, CODEOWNERS, AI instructions, and repository settings require separate configuration. See the [repository standard](../standards/repository-standards.md).

## References

- [GitHub default community health files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file)
- [Issue form syntax](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms)
- [Configuring issue templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)
- [Discussion category form syntax](https://docs.github.com/en/discussions/managing-discussions-for-your-community/syntax-for-discussion-category-forms)
- [Creating discussion category forms](https://docs.github.com/en/discussions/managing-discussions-for-your-community/creating-discussion-category-forms)
- [Creating pull request templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)
- [Accessibility standard](../standards/accessibility.md)
- [Academic integrity standard](../standards/academic-integrity.md)
- [Privacy standard](../standards/privacy.md)
