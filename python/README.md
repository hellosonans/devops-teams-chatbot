# Build and push to Amazon ECR

The GitHub Actions workflow builds this directory and pushes the image to ECR
when files in `python/` or the workflow change on `main`. It can also be run
manually for `main` using **Actions > Build and push to Amazon ECR**. Images
are tagged with the commit SHA and `latest`.

Before running the workflow:

1. Create a private ECR repository in the target AWS account and region.
2. Configure GitHub's OIDC provider in AWS and create an IAM role whose trust
   policy permits this repository and its `main` branch to assume the role.
   Grant the role ECR authorization and permission to push to the repository.
3. Configure the GitHub repository secret `AWS_ROLE_ARN` with the role ARN, and
   repository variables `AWS_REGION` and `ECR_REPOSITORY` with the AWS region
   and ECR repository name.

The running application separately requires AWS credentials and permissions
to read its SSM parameter and S3 object.
